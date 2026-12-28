#!/usr/bin/env python3
"""仕様書1本を丸ごと読ませ、用語の定義と使い方を点検する(chron-classify.py と同じフォルダに置く)"""
import argparse, importlib.util, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("cc", Path(__file__).with_name("chron-classify.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

cc.PROMPT = """あなたは仕様書の査読者です。行番号付きの本文だけを根拠に、直さないと実装者によって解釈が分かれる問題を、重要な順に最大8件挙げてください。
優先順: (1) 同時に成り立たない記述 (2) 定義の循環で意味が決まらない箇所 (3) 役割や手順のつながりの欠落 (4) 中心的な用語の未定義
一般的な英単語の未定義や、本文が implementation-defined と明記した事項は指摘しないこと。用語どうしが参照し合うだけのものは循環としないこと。
各指摘は3行以内で、行番号、原文の短い抜き書き、問題点を書くこと。最後の行に「以上」と書くこと。"""

p = argparse.ArgumentParser()
p.add_argument("document", type=Path)
p.add_argument("--url", default="http://10.0.0.1:8080/v1")
p.add_argument("--model", default="qwen3.8-flash-next-gyro-gyro-s")
p.add_argument("--max-tokens", type=int, default=16384)
p.add_argument("--timeout", type=int, default=1800)
a = p.parse_args()

lines = a.document.read_text(encoding="utf-8-sig").splitlines()
reply = cc.ask(a, "\n".join(f"{n}: {line}" for n, line in enumerate(lines, 1)))
reply = re.sub(r"(?s)^.*</think>", "", reply).strip()
if not reply:
    sys.exit("返答が空です。--max-tokens を増やしてください。")
if not reply.endswith("以上"):
    print("注意: 返答が途中で切れた可能性があります。", file=sys.stderr)
out = Path(f"review-{a.document.stem}.md")
out.write_text(reply + "\n", encoding="utf-8")
print(reply + f"\n-> {out}")