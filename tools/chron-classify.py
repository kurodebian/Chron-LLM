#!/usr/bin/env python3
"""chron-split の出力を結合し、LLMで仕様の項目を抽出・分類する(標準ライブラリのみ)"""
import argparse, hashlib, json, os, re, sys, urllib.request
from collections import Counter
from pathlib import Path

CATEGORIES = ["適用範囲", "原則", "定義", "要求", "制約", "設計判断", "インタフェース", "未決事項"]
PROMPT = """あなたは仕様書の分析者です。本文から仕様の項目を抽出し、JSONだけを出力してください。
形式: {"items":[{"category":"...","statement":"項目の要約(1文)","quote":"根拠となる本文の抜き書き","reason":"本文に理由が書かれていれば記入、なければ空文字"}]}
category は次のどれか: """ + "、".join(CATEGORIES) + """
分類は次の順に調べ、最初に当てはまるものを選ぶこと。
1. 適用範囲: この文書が何を定め、何を定めないか(実装依存という記述を含む)
2. 制約: 禁止や限定 (only, must not, shall not, may not, never)
3. 要求: 満たすべき性質や行為 (must, shall, required)
4. 定義: 用語の意味、構成、性質の説明 (is, are, consists of, is not)
5. 未決事項: 決まっていないと明記されたこと
6. インタフェース: 構成要素の間の入出力
7. 設計判断: 理由を伴う選択
8. 原則: 上のどれにも当たらない基本方針
quote は本文から一字も変えずに写すこと。本文にない内容を足さないこと。項目がなければ {"items":[]}。"""

def read_index(path):
    """index.sexp の1行を辞書にする"""
    token = re.compile(r'\(|\)|"(?:\\.|[^"\\])*"|[^\s()]+')
    for line in path.read_text(encoding="utf-8").split("\n"):
        if not line.strip():
            continue
        stack = [[]]
        for t in token.findall(line):
            if t == "(":
                stack.append([])
            elif t == ")":
                done = stack.pop()
                stack[-1].append(done)
            elif t.startswith('"'):
                stack[-1].append(re.sub(r"\\(.)", r"\1", t[1:-1]))
            else:
                stack[-1].append(None if t == "NIL" else t)
        e = stack[0][0]
        yield {e[i][1:].lower(): e[i + 1] for i in range(0, len(e), 2)}

def merge(folder, limit):
    """同じ見出しの下で隣り合う断片を、limit バイトまで結合する"""
    blocks = []
    for e in read_index(folder / "index.sexp"):
        text = (folder / f"{e['id']}.txt").read_bytes().decode("utf-8-sig")
        first, last = map(int, e["lines"])
        b = blocks[-1] if blocks else None
        if b and b["path"] == (e["path"] or []) and len((b["text"] + text).encode()) <= limit:
            b["text"] += text
            b["last"] = last
            b["ids"].append(e["id"])
        else:
            blocks.append({"ids": [e["id"]], "source": e["source"], "path": e["path"] or [],
                           "first": first, "last": last, "text": text})
    # 見出し・空行・区切り線だけのまとまりは送らない
    return [b for b in blocks if re.sub(r"(?m)^\s*(#{1,6}\s.*|-{3,})?\s*$", "", b["text"]).strip()]

def normalize(s):
    return re.sub(r"[\s*`]", "", s)

def parse_reply(reply, text):
    reply = re.sub(r"(?s)<think>.*?</think>", "", reply)
    items = json.loads(reply[reply.index("{"):reply.rindex("}") + 1])["items"]
    for it in items:
        if it["category"] not in CATEGORIES:
            raise ValueError(f"未知の分類: {it['category']}")
        if not it["statement"]:
            raise ValueError("statement が空")
        q = normalize(it["quote"])
        it["quote_ok"] = bool(q) and q in normalize(text)
    return items

def ask(a, user):
    body = {"model": a.model, "temperature": 0, "max_tokens": a.max_tokens,
            "messages": [{"role": "system", "content": PROMPT}, {"role": "user", "content": user}]}
    headers = {"Content-Type": "application/json"}
    if os.environ.get("STRATA_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["STRATA_API_KEY"]
    req = urllib.request.Request(a.url.rstrip("/") + "/chat/completions", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=a.timeout) as r:
        return json.load(r)["choices"][0]["message"]["content"] or ""

def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path, help="例: out/001-md")
    p.add_argument("--url", default="http://10.0.0.2:8081/v1")
    p.add_argument("--model", default="qwen4-35b-a3b-gsq-rco-iq3_s")
    p.add_argument("--result", type=Path, default=Path("result"))
    p.add_argument("--bytes", type=int, default=2000)
    p.add_argument("--max-tokens", type=int, default=4096)
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--limit", type=int, help="先頭のN件だけ処理")
    p.add_argument("--dry-run", action="store_true", help="LLMを呼ばずに件数を表示")
    a = p.parse_args()

    blocks = merge(a.folder, a.bytes)
    print(f"結合後: {len(blocks)} 件")
    if a.dry_run:
        return
    out = a.result / re.sub(r"[^\w.-]", "_", a.model)
    (out / "cache").mkdir(parents=True, exist_ok=True)
    rows, failed = [], []
    for n, b in enumerate(blocks[: a.limit], 1):
        user = "見出し: " + " > ".join(b["path"]) + "\n本文:\n" + b["text"]
        cache = out / "cache" / (hashlib.sha256((PROMPT + user).encode()).hexdigest() + ".json")
        items = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else None
        error = ""
        for _ in range(3):
            if items is not None:
                break
            try:
                items = parse_reply(ask(a, user), b["text"])
                cache.write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
            except (OSError, ValueError, KeyError, TypeError) as e:
                error = f"{type(e).__name__}: {e}"
        if items is None:
            failed.append({"ids": b["ids"], "error": error})
            print(f"[{n}] 失敗 {error}", file=sys.stderr)
            continue
        for it in items:
            rows.append({"id": f"R{len(rows) + 1:04d}", **it, "source": b["source"],
                         "path": b["path"], "lines": [b["first"], b["last"]], "chunks": b["ids"]})
        print(f"[{n}] {len(items)} 項目")

    (out / "items.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    md = ["# 分類結果"]
    for c in CATEGORIES:
        md.append(f"\n## {c}\n")
        for r in rows:
            if r["category"] == c:
                mark = "" if r["quote_ok"] else " **[要確認: 引用不一致]**"
                md.append(f"- {r['id']} {r['statement']}(行 {r['lines'][0]}–{r['lines'][1]}){mark}")
    (out / "items.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"項目 {len(rows)}、引用不一致 {sum(not r['quote_ok'] for r in rows)}、失敗 {len(failed)}")
    print(dict(Counter(r["category"] for r in rows)), "->", out)
    (out / "failed.json").write_text(json.dumps(failed, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main()