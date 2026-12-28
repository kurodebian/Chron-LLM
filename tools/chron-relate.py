#!/usr/bin/env python3
"""items.jsonl の項目どうしの関係を判定する(chron-classify.py と同じフォルダに置く)"""
import argparse, hashlib, importlib.util, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("cc", Path(__file__).with_name("chron-classify.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

TYPES = ["矛盾", "同じ内容", "依存", "理由", "制約", "詳細化"]
cc.PROMPT = """仕様の項目一覧と対象項目が与えられます。対象と直接の関係がある項目だけを挙げ、JSONだけを出力してください。
ここで扱うのは仕様の項目どうしの論理関係です。本文が述べる「因果(causal)状態の進展」とは区別してください。
形式: {"relations":[{"to":"R0000","type":"...","why":"そう判断した理由(1文)"}]}
type の意味(向きに注意):
依存: 対象は to が成り立つことを前提にする
理由: to は対象がそうである理由になる
制約: 対象は to の行為や性質を限定する
詳細化: 対象は to をより具体的に述べる
同じ内容: 対象と to は言い換えで、意味が同じ
矛盾: 対象と to は同時に成り立たない
話題が似ているだけの項目は挙げない。関係がなければ {"relations":[]}。"""

def parse(reply, target, ids):
    reply = re.sub(r"(?s)<think>.*?</think>", "", reply)
    rels = json.loads(reply[reply.index("{"):reply.rindex("}") + 1])["relations"]
    for r in rels:
        if r["to"] not in ids or r["type"] not in TYPES:
            raise ValueError(f"不正な関係: {r}")
    return [{"from": target, "to": r["to"], "type": r["type"], "why": r.get("why", "")}
            for r in rels if r["to"] != target]

def cycles(edges):
    """互いにたどり着ける項目の組(循環)を返す"""
    def reach(start):
        seen, todo = set(), [start]
        while todo:
            for n in edges.get(todo.pop(), ()):
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        return seen
    r = {n: reach(n) for n in edges}
    return sorted({tuple(sorted(m for m in r[n] if n in r.get(m, ()))) for n in edges if n in r[n]})

def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path, help="items.jsonl がある result のフォルダ")
    p.add_argument("--url", default="http://10.0.0.2:8081/v1")
    p.add_argument("--model", default="qwen4-35b-a3b-ud-iq4_xs")
    p.add_argument("--max-tokens", type=int, default=4096)
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--limit", type=int)
    a = p.parse_args()

    items = [json.loads(l) for l in (a.folder / "items.jsonl").read_text(encoding="utf-8").split("\n") if l]
    by_id = {i["id"]: i for i in items}
    listing = "\n".join(f"{i['id']} [{' > '.join(i['path'])}] {i['statement']} / 原文: {' '.join(i['quote'].split())}"
                        for i in items)
    out = a.folder / ("relations-" + re.sub(r"[^\w.-]", "_", a.model))
    (out / "cache").mkdir(parents=True, exist_ok=True)
    rels, failed = [], []
    for n, it in enumerate(items[: a.limit], 1):
        user = f"項目一覧:\n{listing}\n\n対象: {it['id']}"
        cache = out / "cache" / (hashlib.sha256((cc.PROMPT + user).encode()).hexdigest() + ".json")
        found = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else None
        error = ""
        for _ in range(3):
            if found is not None:
                break
            try:
                found = parse(cc.ask(a, user), it["id"], by_id)
                cache.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
            except (OSError, ValueError, KeyError, TypeError) as e:
                error = f"{type(e).__name__}: {e}"
        if found is None:
            failed.append(it["id"])
            print(f"[{n}] {it['id']} 失敗 {error}", file=sys.stderr)
            continue
        rels += found
        print(f"[{n}/{len(items)}] {it['id']}: {len(found)} 件")

    # 向きのない関係は、逆向きの重複をまとめる
    unique = {}
    for r in rels:
        pair = (r["from"], r["to"])
        if r["type"] in ("矛盾", "同じ内容"):
            pair = tuple(sorted(pair))
        unique.setdefault((r["type"], *pair), r)
    rels = list(unique.values())

    # 「前提にする側 -> される側」に向きをそろえて循環を調べる
    edges = {}
    for r in rels:
        if r["type"] in ("依存", "理由", "詳細化"):
            edges.setdefault(r["from"], set()).add(r["to"])
        elif r["type"] == "制約":
            edges.setdefault(r["to"], set()).add(r["from"])

    (out / "relations.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rels), encoding="utf-8")
    md = ["# 関係の一覧(LLMの推定。要確認)"]
    for t in TYPES:
        md.append(f"\n## {t}\n")
        for r in rels:
            if r["type"] == t:
                md.append(f"- {r['from']} {by_id[r['from']]['statement']}\n"
                          f"  - 相手: {r['to']} {by_id[r['to']]['statement']}\n  - 判断: {r['why']}")
    md.append("\n## 循環\n")
    md += ["- " + ", ".join(c) for c in cycles(edges)]
    (out / "relations.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print({t: sum(r["type"] == t for r in rels) for t in TYPES}, f"循環 {len(cycles(edges))}、失敗 {len(failed)}", "->", out)

if __name__ == "__main__":
    main()
