#!/usr/bin/env python3
"""重複をまとめ、向きのある関係を語順を入れ替えて2回判定する(chron-relate.py の後に実行)"""
import argparse, hashlib, importlib.util, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("cr", Path(__file__).with_name("chron-relate.py"))
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
cc = cr.cc

# 回答 -> (関係の名前, 前提にする側, される側)。0は項目1、1は項目2
ANSWERS = {"1は2を前提にする": ("前提", 0, 1), "2は1を前提にする": ("前提", 1, 0),
           "1は2を詳しくする": ("詳細化", 0, 1), "2は1を詳しくする": ("詳細化", 1, 0),
           "1は2を限定する": ("制約", 1, 0), "2は1を限定する": ("制約", 0, 1), "なし": None}
PROMPT = """仕様の項目1と項目2の関係を、次の中から1つだけ選び、JSONだけを出力してください。
""" + " / ".join(ANSWERS) + """
前提にする: 相手が成り立たないと意味をなさない
詳しくする: 相手の一般的な記述を、範囲を狭めて具体的に述べる(詳しい側が限定的)
限定する: 相手の行為や性質に条件や禁止を課す
話題が似ているだけ、向きが決められない場合は「なし」。
形式: {"answer":"...","why":"1文"}"""

def judge(a, out, by_id, first, second):
    user = "\n".join(f"項目{n}: {by_id[i]['statement']} / 原文: {' '.join(by_id[i]['quote'].split())}"
                     for n, i in enumerate((first, second), 1))
    cache = out / "cache" / (hashlib.sha256((PROMPT + user).encode()).hexdigest() + ".json")
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    cc.PROMPT = PROMPT
    error = ""
    for _ in range(3):
        try:
            reply = re.sub(r"(?s)<think>.*?</think>", "", cc.ask(a, user))
            res = json.loads(reply[reply.index("{"):reply.rindex("}") + 1])
            rel = ANSWERS[res["answer"]]
            ids = (first, second)
            found = [rel[0], ids[rel[1]], ids[rel[2]]] if rel else []
            cache.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
            return found
        except (OSError, ValueError, KeyError, TypeError) as e:
            error = f"{type(e).__name__}: {e}"
    print(f"失敗 {first} {second} {error}", file=sys.stderr)
    return None

def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path, help="items.jsonl がある result のフォルダ")
    p.add_argument("relations", type=Path, help="relations.jsonl")
    p.add_argument("--url", default="http://10.0.0.2:8081/v1")
    p.add_argument("--model", default="qwen4-35b-a3b-ud-iq4_xs")
    p.add_argument("--max-tokens", type=int, default=4096)
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--reject", nargs="*", default=[], help="誤った「同じ内容」の組 例: R0001:R0048")
    a = p.parse_args()

    load = lambda f: [json.loads(l) for l in f.read_text(encoding="utf-8").split("\n") if l]
    items, rels = load(a.folder / "items.jsonl"), load(a.relations)
    by_id = {i["id"]: i for i in items}
    rejected = {frozenset(x.split(":")) for x in a.reject}

    parent = {i: i for i in by_id}
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for r in rels:
        if r["type"] == "同じ内容" and frozenset((r["from"], r["to"])) not in rejected:
            x, y = sorted((root(r["from"]), root(r["to"])))
            parent[y] = x
    groups = {}
    for i in by_id:
        groups.setdefault(root(i), []).append(i)

    pairs = sorted({tuple(sorted((root(r["from"]), root(r["to"])))) for r in rels
                    if r["type"] not in ("同じ内容", "矛盾") and root(r["from"]) != root(r["to"])})
    print(f"項目 {len(by_id)} -> {len(groups)}、再判定する組 {len(pairs)}")
    out = a.folder / ("refined-" + re.sub(r"[^\w.-]", "_", a.model))
    (out / "cache").mkdir(parents=True, exist_ok=True)
    agreed, unsure = [], []
    for n, (x, y) in enumerate(pairs, 1):
        first, swapped = judge(a, out, by_id, x, y), judge(a, out, by_id, y, x)
        if first is None or first != swapped:
            unsure.append((x, y, first, swapped))
        elif first:
            agreed.append(first)
        print(f"[{n}/{len(pairs)}] {x} {y}: {'一致' if first == swapped and first is not None else '不一致'}")

    # 制約は「限定される側 -> 限定する側」の向きなので、表示名で明示する
    agreed = [["限定を受ける" if k == "制約" else k, s, t] for k, s, t in agreed]
    edges = {}
    for _, s, t in agreed:
        edges.setdefault(s, set()).add(t)
    loops = cr.cycles(edges)
    conflicts = [r for r in rels if r["type"] == "矛盾"]
    text = lambda i: f"{i} {by_id[i]['statement']}"
    md = ["# 整理結果(LLMの推定。要確認)", "\n## まとめた項目\n"]
    md += [f"- {text(g)} (同じ内容: {', '.join(m[1:])})" for g, m in groups.items() if len(m) > 1]
    md += ["\n## 関係(2回の判定が一致)\n"] + [f"- {text(s)} --{k}--> {text(t)}" for k, s, t in agreed]
    md += ["\n## 要確認(判定が不一致)\n"] + [f"- {text(x)} / {text(y)}: {p} と {q}" for x, y, p, q in unsure]
    md += ["\n## 矛盾の候補\n"] + [f"- {text(r['from'])} / {text(r['to'])}" for r in conflicts]
    md += ["\n## 循環\n"] + ["- " + ", ".join(c) for c in loops]
    (out / "refined.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    label = lambda i: f'{i}["{i} ' + by_id[i]["statement"].replace('"', "'") + '"]'
    graph = ["graph LR"] + [f"  {label(s)} -->|{k}| {label(t)}" for k, s, t in agreed]
    (out / "graph.mmd").write_text("\n".join(graph) + "\n", encoding="utf-8")
    print(f"一致 {len(agreed)}、不一致 {len(unsure)}、循環 {len(loops)} -> {out}")

if __name__ == "__main__":
    main()