#!/usr/bin/env python3
"""下位の仕様書を1本ずつ憲章と照合する(chron-classify.py と同じフォルダに置く)"""
import argparse, hashlib, importlib.util, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("cc", Path(__file__).with_name("chron-classify.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

TYPES = ["違反", "用語のずれ", "未決事項への依存"]
cc.PROMPT = """あなたは仕様の査読者です。「憲章」を基準に「対象文書」を照合し、JSONだけを出力してください。
形式: {"findings":[{"type":"...","constitution_quote":"憲章の抜き書き","document_quote":"対象文書の抜き書き","why":"日本語1文"}]}
type の意味:
違反: 対象文書の記述と憲章の記述が同時に成り立たない
用語のずれ: 同じ語を憲章と違う意味で使っている
未決事項への依存: 憲章の Open Issue を、対象文書が勝手に決めている
抜き書きは原文から一字も変えずに短く写すこと。憲章より詳しいだけの記述、憲章が implementation-defined とする事項の具体化は指摘しないこと。
重要な順に最大8件。該当がなければ {"findings":[]}。"""

def check(reply):
    reply = re.sub(r"(?s)^.*</think>", "", reply)
    found = json.loads(reply[reply.index("{"):reply.rindex("}") + 1])["findings"]
    for f in found:
        if f["type"] not in TYPES or not all(isinstance(f[k], str) for k in ("constitution_quote", "document_quote", "why")):
            raise ValueError("形式が不正")
    return found

def main():
    p = argparse.ArgumentParser()
    p.add_argument("documents", nargs="+", type=Path)
    p.add_argument("--constitution", type=Path, default=Path("docs/00-constitution-v1.1-draft.md"))
    p.add_argument("--url", default="http://10.0.0.2:8081/v1")
    p.add_argument("--model", default="qwen4-35b-a3b-ud-iq4_xs")
    p.add_argument("--max-tokens", type=int, default=8192)
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--notes", type=Path, help="裁定済みの解釈を書いたファイル")
    a = p.parse_args()

    base = a.constitution.read_text(encoding="utf-8-sig")
    notes = a.notes.read_text(encoding="utf-8-sig") if a.notes else ""
    if notes:
        cc.PROMPT += "\n「裁定済みの解釈」の条件に当てはまる記述は指摘しないこと。条件から外れる場合は指摘すること。"
    out = Path("result-comply") / re.sub(r"[^\w.-]", "_", a.model)
    (out / "cache").mkdir(parents=True, exist_ok=True)
    md = ["# 憲章との照合(LLMの推定。要確認)"]
    for doc in a.documents:
        if doc.name.startswith("00-constitution"):
            continue
        text = doc.read_text(encoding="utf-8-sig")
        user = f"=== 憲章 ===\n{base}\n=== 対象文書: {doc.name} ===\n{text}"
        if notes:
            user = f"=== 裁定済みの解釈 ===\n{notes}\n{user}"
        cache = out / "cache" / (hashlib.sha256((cc.PROMPT + user).encode()).hexdigest() + ".json")
        found = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else None
        error = ""
        for _ in range(3):
            if found is not None:
                break
            try:
                found = check(cc.ask(a, user))
                cache.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
            except (OSError, ValueError, KeyError, TypeError) as e:
                error = f"{type(e).__name__}: {e}"
        md.append(f"\n## {doc.name}\n")
        if found is None:
            md.append(f"- **照合失敗**: {error}")
            print(f"{doc.name}: 失敗 {error}", file=sys.stderr)
            continue
        for f in found:
            q, c = cc.normalize(f["document_quote"]), cc.normalize(f["constitution_quote"])
            ok = q and c and q in cc.normalize(text) and c in cc.normalize(base)
            md.append(f"- [{f['type']}]{'' if ok else ' **[引用不一致]**'} {f['why']}\n"
                      f"  - 憲章: {' '.join(f['constitution_quote'].split())}\n"
                      f"  - 文書: {' '.join(f['document_quote'].split())}")
        if not found:
            md.append("- 指摘なし")
        print(f"{doc.name}: {len(found)} 件")
        (out / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("->", out / "report.md")

if __name__ == "__main__":
    main()