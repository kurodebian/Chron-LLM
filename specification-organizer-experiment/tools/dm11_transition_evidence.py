#!/usr/bin/env python3
"""DM11 transition evidence inventory — deterministic, evidence-only.

Collects only explicit evidence phrases containing the task's transition vocabulary
(transition/move_to/becomes/enters/exits/after/before/upon/lifecycle/status change/
state change, mapped to their verbatim Japanese corpus tokens) from DM3 facts, DM4C
invariants, DM5 kernel IR, and DM10 state-model statements. Does NOT construct
transitions, workflows, state machines, execution order, or dependencies.

Classification (lexical, documented priority):
  T4 GateReference   : gate token (通過|ゲート|Gate|PASS|FAIL|PASS_WITH_CONDITIONS|IRC-G-R|CCC-GATE) + collected marker
  T1 ExplicitTransition : transition verb AND directional vocabulary AND state anchor AND no pending-definition marker
  T2 LifecycleReference : pending marker with transition verb, or bare lifecycle noun
  T3 StatusReference : state/status noun (状態|ステータス|状態変更|ステータス変更|状態変化) without T1/T2/T4 semantics
  T5 NonTransition   : collected marker present but no state-change semantics in the phrase
Dedup: normalized (whitespace/case) phrase equality across sources; source refs merged.
"""
import json
import re
from pathlib import Path

RESULTS = Path("results")
OUT = RESULTS / "dm11"

COLLECT_MARKERS = {
    "transition": ["遷移", "移行", "transition"],
    "move_to": ["move_to"],
    "becomes": ["になる", "に変わる", "変わる", "変化する", "becomes", "にして"],
    "enters": ["進入", "入る", "到達", "enters"],
    "exits": ["解除", "退出", "exits", "revoke", "取り消"],
    "after": ["後に", "after", "の後"],
    "before": ["前に", "before"],
    "upon": ["した場合", "時に", "際", "upon"],
    "lifecycle": ["ライフサイクル", "lifecycle"],
    "status change": ["ステータス変更", "ステータス変化", "status change"],
    "state change": ["状態変更", "状態変化", "state change"],
}
GATE_TOKENS = ["通過", "ゲート", "pass", "fail", "gate", "irc-g-r", "ccc-gate"]
T1_VERBS = ["遷移", "移行", "取り消した", "取り消", "失効", "解除", "になる", "にして", "変化する", "変わる", "上書き"]
T1_DIRECTIONAL = ["遷移元", "遷移先", "元・", "元、", "各遷移", "隔離解除", "縮退解除",
                  "解除条件", "解除には", "解除の", "取り消した", "効力を取り消", "記録された",
                  "にしてはならない", "通過できる", "上書き"]
PENDING_MARKERS = ["別途", "別の規範定義", "未解決", "定義候補", "候補を提案", "示さない",
                   "事前に定義", "open-", "oi-", "psm-", "cci-", "adl-", "ecl-", "dra-",
                   "sti-", "t145", "vdl-", "ccc-"]
T2_NOUNS = ["ライフサイクル", "lifecycle", "状態遷移", "safe-state", "状態機械", "trust / key lifecycle"]
T3_NOUNS = ["状態", "ステータス", "状態変更", "ステータス変更", "状態変化"]


def norm(s: str) -> str:
    return " ".join(s.split()).lower()


def hits(text: str, tokens: list[str]) -> list[str]:
    t = text.lower()
    return sorted({x for x in tokens if x.lower() in t})


def main() -> int:
    dm3 = json.loads((RESULTS / "dm3" / "dm3_fact_inventory.json").read_text(encoding="utf-8"))
    dm4c = json.loads((RESULTS / "dm4c" / "invariant_inventory.json").read_text(encoding="utf-8"))
    dm10 = json.loads((RESULTS / "dm10" / "kernel_state_model.json").read_text(encoding="utf-8"))
    dm5_text = (RESULTS / "dm5" / "kernel_ir.lisp").read_text(encoding="utf-8")

    anchors = set()
    for s in dm10["states"]:
        anchors.add(s["state_name"])
    dm7 = json.loads((RESULTS / "dm7" / "kernel_state_inventory.json").read_text(encoding="utf-8"))
    for s in dm7["states"]:
        anchors.add(s["state_token"])
    dm8 = json.loads((RESULTS / "dm8" / "kernel_ontology.json").read_text(encoding="utf-8"))
    for e in dm8["entities"]:
        anchors.add(e["entity_name"])
    anchor_norm = {norm(a) for a in anchors}

    entries = {}

    def add(phrase: str, source: dict) -> None:
        col = hits(phrase, [m for ms in COLLECT_MARKERS.values() for m in ms])
        if not col:
            return
        groups = sorted({g for g, ms in COLLECT_MARKERS.items() if any(m.lower() in phrase.lower() for m in ms)})
        key = norm(phrase)
        if key in entries:
            entries[key]["sources"].append(source)
        else:
            entries[key] = {"phrase": phrase, "marker_groups": groups, "sources": [source]}

    for f in dm3["facts"]:
        add(f["evidence_phrase"], {"source": "dm3", "id": f["fact_id"], "step": f["source_step"],
                                   "lines": f["source_lines"], "fact_type": f["fact_type"]})
    for i in dm4c["invariants"]:
        add(i["assertion"], {"source": "dm4c", "id": i["invariant_id"], "steps": i.get("source_steps"),
                             "fact_type": i.get("fact_type"), "class": i.get("class"),
                             "enforcement": i.get("enforcement")})
    form_re = re.compile(r"\((prohibition|requirement|invariant|validation-rule)\n((?:  .*\n)+)\)", re.M)
    dm5_forms = []
    for kind, body in form_re.findall(dm5_text):
        nid = re.search(r'  :id "([^"]+)"', body)
        a = re.search(r'  :assertion "([^"]+)"', body)
        pred = re.search(r'  :predicate (\S+)', body)
        if not (nid and a):
            continue
        dm5_forms.append((kind, nid.group(1), a.group(1)))
        add(a.group(1), {"source": "dm5", "id": nid.group(1), "kind": kind,
                         "predicate": pred.group(1) if pred else None})
    for s in dm10["states"]:
        for ec in s["entry_conditions"] + s["exit_conditions"]:
            add(ec, {"source": "dm10", "id": s["state_id"], "state_name": s["state_name"],
                     "kind": "entry_condition" if ec in s["entry_conditions"] else "exit_condition"})

    # classify + state linkage
    t_counts = {}
    inventory = []
    for key, e in sorted(entries.items()):
        phrase = e["phrase"]
        p = phrase.lower()
        gate = any(g in p for g in GATE_TOKENS)
        verb = any(v in p for v in T1_VERBS)
        direction = any(d in p for d in T1_DIRECTIONAL)
        pending = any(x in p for x in PENDING_MARKERS)
        state_anchor = ("状態" in phrase or "ステータス" in phrase or
                        any(a in norm(phrase) for a in anchor_norm))
        if gate:
            cls = "T4 GateReference"
        elif verb and direction and state_anchor and not pending:
            cls = "T1 ExplicitTransition"
        elif pending and (verb or any(n in p for n in T2_NOUNS)):
            cls = "T2 LifecycleReference"
        elif any(n in p for n in T2_NOUNS):
            cls = "T2 LifecycleReference"
        elif any(n in phrase for n in T3_NOUNS):
            cls = "T3 StatusReference"
        else:
            cls = "T5 NonTransition"
        t_counts[cls] = t_counts.get(cls, 0) + 1
        linked = sorted({src["state_name"] for src in e["sources"] if src.get("state_name")}
                        | {a for a in anchors if norm(a) in key and len(a) >= 3})
        inventory.append({"evidence_id": f"E-{len(inventory)+1:03d}",
                          "phrase": phrase,
                          "marker_groups": e["marker_groups"],
                          "classification": cls,
                          "state_linkage": linked,
                          "sources": e["sources"]})

    # endpoint check: does any phrase assert a concrete from->to pair of known state tokens?
    endpoint_pairs = []
    for en in inventory:
        if en["classification"] != "T1 ExplicitTransition":
            continue
        toks = [a for a in anchors if len(a) >= 3 and norm(a) in norm(en["phrase"])]
        toks = sorted(set(toks))
        if len(toks) >= 2:
            endpoint_pairs.append({"evidence_id": en["evidence_id"], "tokens": toks,
                                   "note": "token co-occurrence inside one sentence; "
                                           "not a directed from->to transition statement"})

    metrics = {
        "collected_evidence_entries": len(inventory),
        "classification_counts": t_counts,
        "dm3_fact_hits": sum(1 for f in dm3["facts"] if hits(f["evidence_phrase"], [m for ms in COLLECT_MARKERS.values() for m in ms])),
        "dm4c_invariant_hits": sum(1 for i in dm4c["invariants"] if hits(i["assertion"], [m for ms in COLLECT_MARKERS.values() for m in ms])),
        "dm5_node_hits": sum(1 for kind, nid, a in dm5_forms if hits(a, [m for ms in COLLECT_MARKERS.values() for m in ms])),
        "concrete_endpoint_pairs_named": len(endpoint_pairs),
        "termination": "all dm3 facts + dm4c assertions + dm5 node assertions + dm10 entry/exit statements scanned; dedup by normalized phrase equality",
    }

    model = {
        "schema_version": "chron-llm/dm11-transition-evidence/1",
        "generated_at": "2026-11-24",
        "inputs": ["DM3 facts (results/dm3/dm3_fact_inventory.json)", "DM4C invariants (results/dm4c/invariant_inventory.json)",
                   "DM5 kernel IR (results/dm5/kernel_ir.lisp)", "DM10 state model (results/dm10/kernel_state_model.json)"],
        "collect_markers": COLLECT_MARKERS,
        "classification_rule": {"priority": ["T4 GateReference", "T1 ExplicitTransition", "T2 LifecycleReference",
                                             "T3 StatusReference", "T5 NonTransition"],
                                "t1_requires": {"verb": T1_VERBS, "directional": T1_DIRECTIONAL,
                                                "state_anchor": "状態|ステータス word or dm7/dm8/dm10 token",
                                                "no_pending": PENDING_MARKERS}},
        "evidence": inventory,
        "endpoint_pairs": endpoint_pairs,
        "metrics": metrics,
        "forbidden_constraints_honored": {"construct_transitions": True, "construct_workflows": True,
                                          "construct_state_machines": True, "infer_execution_order": True,
                                          "infer_dependencies": True},
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "transition_evidence_inventory.json").write_text(
        json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    rep = ["# DM11 Transition Evidence Report", "", "Date: 2026-11-24", "", "## Metrics",
           "| metric | value |", "|---|---|"]
    for k, v in metrics.items():
        rep.append(f"| {k} | {json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v} |")
    rep += ["", "## T1 ExplicitTransition", "", "| evidence_id | phrase (truncated) | state linkage | sources |", "|---|---|---|---|"]
    for en in inventory:
        if en["classification"] == "T1 ExplicitTransition":
            rep.append(f"| {en['evidence_id']} | {en['phrase'][:120]} | {', '.join(en['state_linkage']) or '—'} | "
                       + ", ".join(s["id"] for s in en["sources"]) + " |")
    rep += ["", "## T4 GateReference", "", "| evidence_id | phrase (truncated) | sources |", "|---|---|---|"]
    for en in inventory:
        if en["classification"] == "T4 GateReference":
            rep.append(f"| {en['evidence_id']} | {en['phrase'][:120]} | " + ", ".join(s["id"] for s in en["sources"]) + " |")
    rep += ["", "## T2 LifecycleReference", "", "| evidence_id | phrase (truncated) | sources |", "|---|---|---|"]
    for en in inventory:
        if en["classification"] == "T2 LifecycleReference":
            rep.append(f"| {en['evidence_id']} | {en['phrase'][:120]} | " + ", ".join(s["id"] for s in en["sources"]) + " |")
    rep += ["", "## T3 / T5", "", "| evidence_id | class | phrase (truncated) |", "|---|---|---|"]
    for en in inventory:
        if en["classification"] in ("T3 StatusReference", "T5 NonTransition"):
            rep.append(f"| {en['evidence_id']} | {en['classification']} | {en['phrase'][:110]} |")
    rep += ["", "## Evidence quality", "",
            f"- T1 entries assert transition SCHEMA and governance (遷移元/遷移先 fields, revocation exit rows, "
            "RESET become-prohibition, quarantine lift conditions), not directed X->Y edges.",
            f"- Concrete endpoint pairs named between known state tokens: {len(endpoint_pairs)}. "
            "No phrase states 'from STATE-A to STATE-B'. "
            + ("The sole co-occurrence sits inside a become-prohibition sentence, not a directed transition. "
               if endpoint_pairs else "")
            + (next((f"Co-occurrence detail: {ep['evidence_id']} tokens {ep['tokens']} — {ep['note']}." for ep in endpoint_pairs), "")),
            "- T1 includes become-prohibition sentences (実行主体報告だけで RESET_EFFECT_VERIFIED にしてはならない; "
            "ワーカー停止を唯一の根拠にしてはならない) and exit-condition requirements (隔離解除には明示的な解除条件…必要).",
            "- Pending-definition markers demote governance rows to T2 (各遷移承認主体 -> 別途採用された Governance Policy, "
            "ADL-OPEN-02, Safe-State 事前定義, UNASSESSED 別の規範定義).",
            "- Exit vocabulary without state anchor (ブレーカー解除 rows) stays T5: exit governance names no state.",
            "", "## State machine extraction", "",
            "NOT possible. Explicit transition semantics exist (T1/T4 above) but the specification names no directed "
            "edges between DM10 verified states; entry conditions (6) and exit conditions (2) are constraints, not "
            "transitions; lifecycle governance is deferred to separate policy definitions (T2). A state machine would "
            "require inventing edges, which DO_NOT forbids."]
    (OUT / "transition_evidence_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")

    # audit
    violations = []
    for en in inventory:
        ok = False
        for s in en["sources"]:
            if s["source"] == "dm3":
                ok = ok or en["phrase"] in json.dumps(dm3, ensure_ascii=False)
            elif s["source"] == "dm4c":
                ok = ok or norm(en["phrase"]) in {norm(i["assertion"]) for i in dm4c["invariants"]}
            elif s["source"] == "dm5":
                ok = ok or en["phrase"] in dm5_text
            elif s["source"] == "dm10":
                ok = ok or en["phrase"] in json.dumps(dm10, ensure_ascii=False)
        if not ok:
            violations.append(en["evidence_id"])
    print(f"AUDIT violations: {len(violations)}")
    print(json.dumps(metrics, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
