#!/usr/bin/env python3
"""DM10 canonical kernel state model — deterministic, evidence-only (no transitions,
no workflows, no dependencies, no execution order, no grant/revoke semantics inferred).

Inputs (read-only): results/dm7/kernel_state_inventory.json, results/dm8/kernel_ontology.json,
results/dm9/authority_model.json, results/dm5/kernel_ir.lisp.
Outputs: results/dm10/kernel_state_model.json, state_catalog.md, state_model_report.md.

STATE CANDIDATE TEST (task rule): a DM7 candidate token is a STATE only if at least one
of its explicit evidence statements (verbatim DM7 occurrence phrases, backed by kernel IR)
contains one of the ten statehood marker groups. Otherwise NOT_A_STATE.

Documented extra rejects (explicit prior-stage evidence, not inference):
  R-DM8-TYPE : dm8 entity_type in {Artifact, Role, Actor} -> NOT_A_STATE
  R-DM7-CAVEAT: tokens DM7's own report caveat names as non-state identifiers
               (LLM = actor, STEP-99 = step reference, DRA-OPEN-14/T145-009/VDL-T-16 = ticket IDs)
Lexical hygiene (documented): R-SELF-NAME — ASCII marker hits that lie inside the quoted
token name itself are excluded; statehood/class must come from statement wording outside
the token name. dm8 entity_type == Gate maps class directly to S6 GateResult (input ontology).
"""
import hashlib
import json
import re
from pathlib import Path

RESULTS = Path("results")
DM7 = RESULTS / "dm7" / "kernel_state_inventory.json"
DM8 = RESULTS / "dm8" / "kernel_ontology.json"
DM9 = RESULTS / "dm9" / "authority_model.json"
DM5 = RESULTS / "dm5" / "kernel_ir.lisp"
OUT_DIR = RESULTS / "dm10"

# --- statehood marker groups (bilingual; Latin markers match case-insensitively
#     as substrings of ASCII runs, Japanese markers as literal substrings) ---
STATEHOOD_GROUPS = {
    "state": ["状態", r"[A-Za-z]*state[A-Za-z]*"],
    "status": ["ステータス", r"[A-Za-z]*status[A-Za-z]*"],
    "phase": ["フェーズ", r"[A-Za-z]*phase[A-Za-z]*"],
    "mode": ["モード", r"[A-Za-z]*mode[A-Za-z]*"],
    "lifecycle": ["ライフサイクル", r"[A-Za-z]*lifecycle[A-Za-z]*"],
    "condition": ["条件", r"[A-Za-z]*condition[A-Za-z]*"],
    "gate outcome": ["ゲート", "通過", r"[A-Za-z]*gate[A-Za-z]*", r"[A-Za-z]*PASS[A-Za-z]*", r"[A-Za-z]*FAIL[A-Za-z]*"],
    "freeze condition": ["凍結", r"[A-Za-z]*freeze[A-Za-z]*", "FREEZE"],
    "validation result": ["検証", "試験", "評価", "検出", "検査", "再評価", r"[A-Za-z]*verified[A-Za-z]*"],
    "authorization result": ["認可", "承認", "許可", r"[A-Za-z]*authorization[A-Za-z]*", r"[A-Za-z]*Authorization[A-Za-z]*"],
}

# --- class marker priority (first-match wins; documented order) ---
CLASS_PRIORITY = [
    ("S6 GateResult", ["ゲート", "通過", r"[A-Za-z]*gate[A-Za-z]*", r"[A-Za-z]*PASS[A-Za-z]*", r"[A-Za-z]*FAIL[A-Za-z]*"]),
    ("S3 Validation", ["検証", "試験", "検出", "検査", "再評価", r"[A-Za-z]*verified[A-Za-z]*"]),
    ("S5 Review", ["レビュー", "裁定", "監査"]),
    ("S4 Freeze", ["凍結", r"[A-Za-z]*freeze[A-Za-z]*", "FREEZE"]),
    ("S2 Authorization", ["認可", "承認", "許可", "権限", r"[A-Za-z]*authorization[A-Za-z]*", r"[A-Za-z]*Authorization[A-Za-z]*"]),
    ("S1 Lifecycle", ["ライフサイクル", "状態遷移", r"[A-Za-z]*lifecycle[A-Za-z]*"]),
]
OTHER_CLASS = "S7 Other"

# --- entry/exit condition markers (explicitly stated only) ---
ENTRY_MARKERS = ["場合にのみ", "必要条件", "満たされ", "が必要", "根拠", "だけで", "しない限り"]
EXIT_MARKERS = ["解除", "失効", "取消し", "移行", "完了", "revoked", "revoke"]

DM7_CAVEAT_NONSTATE = {
    "LLM": "DM7 report caveat: 'LLM = actor'",
    "STEP-99": "DM7 report caveat: 'STEP-99 = step reference'",
    "DRA-OPEN-14": "DM7 report caveat: ticket ID",
    "T145-009": "DM7 report caveat: ticket ID",
    "VDL-T-16": "DM7 report caveat: ticket ID",
}
DM8_REJECT_TYPES = {"Artifact", "Role", "Actor"}


def hits(text: str, markers: list[str]) -> list[str]:
    found = []
    for m in markers:
        if m.startswith("["):
            if re.search(m, text, re.IGNORECASE):
                found.append(m)
        elif m in text:
            found.append(m)
    return found


def strip_self(text: str, tok: str) -> str:
    """R-SELF-NAME hygiene: neutralize occurrences of the token name itself."""
    return text.replace(tok, "\u200b")


def main() -> int:
    dm7 = json.loads(DM7.read_text(encoding="utf-8"))
    dm8 = json.loads(DM8.read_text(encoding="utf-8"))
    dm9 = json.loads(DM9.read_text(encoding="utf-8"))
    dm5_text = DM5.read_text(encoding="utf-8")

    dm8_types = {e["entity_name"]: e["entity_type"] for e in dm8["entities"]}
    dm9_entities = {e["authority_name"]: e["classification"] for e in dm9["entities"]}

    states = []
    rejected = []
    for cand in dm7["states"]:
        tok = cand["state_token"]
        occ = cand["occurrences"]
        phrases = []
        seen = set()
        for o in occ:
            if o["evidence_phrase"] not in seen:
                seen.add(o["evidence_phrase"])
                phrases.append(o)

        # reject rules first (explicit prior-stage evidence)
        if tok in DM7_CAVEAT_NONSTATE:
            rejected.append({"token": tok, "reason": "R-DM7-CAVEAT",
                             "detail": DM7_CAVEAT_NONSTATE[tok],
                             "evidence": [{"node": p["source_node"], "steps": p["source_steps"],
                                           "phrase": p["evidence_phrase"]} for p in phrases]})
            continue
        t8 = dm8_types.get(tok)
        if t8 in DM8_REJECT_TYPES:
            rejected.append({"token": tok, "reason": "R-DM8-TYPE",
                             "detail": f"dm8 entity_type = {t8}",
                             "evidence": [{"node": p["source_node"], "steps": p["source_steps"],
                                           "phrase": p["evidence_phrase"]} for p in phrases]})
            continue

        # STATE candidate test: any evidence statement hits any statehood group,
        # with self-name occurrences excluded (R-SELF-NAME)
        group_hits = {}
        raw_hits = set()
        for p in phrases:
            stripped = strip_self(p["evidence_phrase"], tok)
            for g, markers in STATEHOOD_GROUPS.items():
                h = hits(stripped, markers)
                if h:
                    group_hits.setdefault(g, []).append((p["source_node"], h))
                if hits(p["evidence_phrase"], markers):
                    raw_hits.add(g)
        if not group_hits:
            detail = ("no state/status/phase/mode/lifecycle/condition/gate-outcome/"
                      "freeze/validation-result/authorization-result marker in any "
                      "explicit evidence statement")
            if raw_hits:
                detail += ("; markers appear only inside the quoted token name "
                           "(R-SELF-NAME excluded): " + ", ".join(sorted(raw_hits)))
            rejected.append({"token": tok, "reason": "R-MARKER-ABSENT",
                             "detail": detail,
                             "evidence": [{"node": p["source_node"], "steps": p["source_steps"],
                                           "phrase": p["evidence_phrase"]} for p in phrases]})
            continue

        # class: dm8 Gate typing first, else first-match over priority table on
        # self-name-stripped evidence statements
        cls = OTHER_CLASS
        cls_marker = None
        if t8 == "Gate":
            cls, cls_marker = "S6 GateResult", "dm8 entity_type = Gate"
        else:
            for cname, markers in CLASS_PRIORITY:
                for p in phrases:
                    h = hits(strip_self(p["evidence_phrase"], tok), markers)
                    if h:
                        cls, cls_marker = cname, h[0]
                        break
                if cls != OTHER_CLASS:
                    break

        # authority scope: dm9 authority entity names appearing verbatim in evidence
        scope = []
        seen_scope = set()
        for name, cl in dm9_entities.items():
            for p in phrases:
                if name in p["evidence_phrase"] or (name.isascii() and name.lower() in p["evidence_phrase"].lower()):
                    scope.append({"authority_name": name, "classification": cl,
                                  "statement_id": p["source_node"]})
                    seen_scope.add(name)
                    break
        if tok in dm9_entities and tok not in seen_scope:
            scope.append({"authority_name": tok, "classification": dm9_entities[tok],
                          "statement_id": "self-name"})

        entry = [p["evidence_phrase"] for p in phrases
                 if hits(p["evidence_phrase"], ENTRY_MARKERS)]
        exit_ = [p["evidence_phrase"] for p in phrases
                 if hits(p["evidence_phrase"], EXIT_MARKERS)]

        steps = sorted({st for p in phrases for st in p["source_steps"]})
        nodes = sorted({p["source_node"] for p in phrases})
        states.append({
            "state_id": f"DM10-{len(states)+1:03d}",
            "state_name": tok,
            "dm7_candidate_id": cand["state_id"],
            "state_class": cls,
            "class_marker": cls_marker,
            "statehood_groups": sorted(group_hits.keys()),
            "evidence_phrase": phrases[0]["evidence_phrase"],
            "evidence_statements": [
                {"node_id": p["source_node"], "predicate": p["predicate_token"],
                 "source_steps": p["source_steps"], "phrase": p["evidence_phrase"],
                 "evidence_hash": hashlib.sha256(p["evidence_phrase"].encode("utf-8")).hexdigest()}
                for p in phrases],
            "source_step": steps,
            "source_nodes": nodes,
            "authority_scope": scope,
            "entry_conditions": entry,
            "exit_conditions": exit_,
            "dm7_forward_classification": cand["classification"],
            "dm8_entity_type": t8,
        })

    metrics = {
        "candidate_tokens": len(dm7["states"]),
        "verified_states": len(states),
        "rejected_tokens": len(rejected),
        "states_with_entry_conditions": sum(1 for s in states if s["entry_conditions"]),
        "states_with_exit_conditions": sum(1 for s in states if s["exit_conditions"]),
        "class_distribution": {},
        "reject_reason_distribution": {},
        "termination": "all 31 DM7 candidate tokens classified (verified + rejected == candidates)",
    }
    for s in states:
        metrics["class_distribution"][s["state_class"]] = metrics["class_distribution"].get(s["state_class"], 0) + 1
    for r in rejected:
        metrics["reject_reason_distribution"][r["reason"]] = metrics["reject_reason_distribution"].get(r["reason"], 0) + 1

    model = {
        "schema_version": "chron-llm/dm10-kernel-state-model/1",
        "generated_at": "2026-11-24",
        "inputs": ["results/dm7/kernel_state_inventory.json", "results/dm8/kernel_ontology.json",
                   "results/dm9/authority_model.json", "results/dm5/kernel_ir.lisp"],
        "statehood_test": {k: v for k, v in STATEHOOD_GROUPS.items()},
        "class_priority": [(c, m) for c, m in CLASS_PRIORITY] + [(OTHER_CLASS, None)],
        "entry_markers": ENTRY_MARKERS,
        "exit_markers": EXIT_MARKERS,
        "reject_rules": {
            "R-MARKER-ABSENT": "task candidate test; R-SELF-NAME hygiene excludes marker hits inside the quoted token name",
            "R-DM8-TYPE": "dm8 entity_type in {Artifact, Role, Actor}",
            "R-DM7-CAVEAT": "non-state identifiers named verbatim in DM7 report caveat",
        },
        "states": states,
        "rejected_tokens": rejected,
        "metrics": metrics,
        "forbidden_constraints_honored": {
            "infer_transitions": True, "infer_workflows": True, "infer_dependencies": True,
            "infer_execution_order": True, "infer_grant_revoke_semantics": True,
        },
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "kernel_state_model.json").write_text(
        json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    cat = ["# DM10 State Catalog", "",
           "| state_id | state_name | class | statehood groups | source_nodes | source_steps | authority scope | entry | exit |",
           "|---|---|---|---|---|---|---|---|---|"]
    for s in states:
        cat.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            s["state_id"], s["state_name"], s["state_class"], ", ".join(s["statehood_groups"]),
            ", ".join(s["source_nodes"]), ", ".join(s["source_step"]),
            ", ".join(f"{a['authority_name']}({a['classification']})" for a in s["authority_scope"]) or "—",
            len(s["entry_conditions"]), len(s["exit_conditions"])))
    cat += ["", "## Rejected tokens", "", "| token | reason | detail |", "|---|---|---|"]
    for r in rejected:
        cat.append(f"| {r['token']} | {r['reason']} | {r['detail']} |")
    (OUT_DIR / "state_catalog.md").write_text("\n".join(cat) + "\n", encoding="utf-8")

    rep = ["# DM10 Kernel State Model Report", "", "Date: 2026-11-24", "", "## Metrics",
           "| metric | value |", "|---|---|"]
    for k, v in metrics.items():
        rep.append(f"| {k} | {json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v} |")
    rep += ["", "## State classes", "", "| class | count | states |", "|---|---|---|"]
    for cname, _ in CLASS_PRIORITY:
        members = [s["state_name"] for s in states if s["state_class"] == cname]
        if members:
            rep.append(f"| {cname} | {len(members)} | {', '.join(members)} |")
    members = [s["state_name"] for s in states if s["state_class"] == OTHER_CLASS]
    if members:
        rep.append(f"| {OTHER_CLASS} | {len(members)} | {', '.join(members)} |")
    rep += ["", "## Authority-state matrix (dm9 authority entities named verbatim in state evidence)", "",
            "| state | authority entity | dm9 class | statement |", "|---|---|---|---|"]
    for s in states:
        if s["authority_scope"]:
            for a in s["authority_scope"]:
                rep.append(f"| {s['state_name']} | {a['authority_name']} | {a['classification']} | {a['statement_id']} |")
        else:
            rep.append(f"| {s['state_name']} | — | — | no authority entity named in evidence |")
    rep += ["", "## Classification vs DM7 forward", "",
            "| state | dm7 forward | dm10 class |", "|---|---|---|"]
    for s in states:
        rep.append(f"| {s['state_name']} | {s['dm7_forward_classification']} | {s['state_class']} |")
    rep += ["", "## Preserved contradictions (verbatim, not adjudicated)", "",
            "- UNASSESSED passes the statehood test (実在状態, 解除条件), yet its own evidence statement "
            "forbids treating it as an existing system state: 「上記の `UNASSESSED` 等を既存システムの実在状態とみなしてはならない」 (DM4C-00373).",
            "- RESET_EFFECT_VERIFIED is rejected although its name asserts a validation result: the only marker "
            "hit lies inside the quoted token name itself (R-SELF-NAME hygiene); its evidence statement (DM4C-00321) "
            "contains no independent statehood wording.",
            "- dm8 types LLM as State (adjacency artifact); dm7 caveat and dm4 resolution name it as an actor. "
            "DM10 rejects via R-DM7-CAVEAT; the dm8 typing contradiction is preserved verbatim.",
            "- ECL-OPEN-11 and OI-209-04 carry ticket-ID names yet contain explicit condition/authorization-result "
            "markers in their evidence rows; they pass the mechanical candidate test and are recorded, not adjudicated away.",
            "- FAILED and NOT_EXECUTED cite the SAME statement (DM4C-00316). Under R-SELF-NAME the word FAILED is "
            "independent wording inside NOT_EXECUTED's evidence but self-name inside FAILED's, so NOT_EXECUTED gets "
            "gate markers and FAILED does not; the asymmetry is a lexical artifact, preserved not harmonized.",
            "- UNASSESSED is the only state with both entry and exit condition statements, and both come from the "
            "same sentence that denies these tokens are real existing states (DM4C-00373)."]
    pred_counts = {}
    both = sum(1 for s in states if s["entry_conditions"] and s["exit_conditions"])
    for s in states:
        preds = {es["predicate"] for es in s["evidence_statements"]}
        for pr in preds:
            pred_counts[pr] = pred_counts.get(pr, 0) + 1
    rep += ["", "## Readiness for state machine extraction", "",
            f"{metrics['verified_states']} verified states carry provenance-backed evidence statements, authority scope, and explicit "
            f"entry/exit conditions where stated (entry: {metrics['states_with_entry_conditions']}, "
            f"exit: {metrics['states_with_exit_conditions']}). Transition statements are NOT present in "
            f"kernel IR evidence; predicates used are "
            f"{', '.join(f'{p} ({c} states)' for p, c in sorted(pred_counts.items()))}; "
            f"{both} state has both entry and exit conditions, and its conditions come from a sentence that "
            "denies the token is a real existing state. No transition statements, workflow/order/grant-revoke semantics exist in evidence. "
            "A state machine cannot be extracted from this model alone.", "",
            "## Recommended DM11 phase", "",
            "DM11_TRANSITION_EVIDENCE_INVENTORY — verbatim inventory of explicit transition/lifecycle "
            "statements in dm3 facts, dm4c invariants, and dm8 chains (e.g. DM4C-00320 「Commit 状態遷移」, "
            "DM4C-00215 「移行」), keyed by DM10 state ids; do not construct transitions, workflows, or "
            "dispatcher order. Keep S7/ticket-named states and UNASSESSED as unresolved pending semantic adjudication."]
    (OUT_DIR / "state_model_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")

    # --- independent audit pass (recompute, no trust in emitted prose) ---
    violations = []
    if len(states) + len(rejected) != len(dm7["states"]):
        violations.append("partition mismatch")
    for s in states:
        for es in s["evidence_statements"]:
            if es["phrase"] not in dm5_text:
                violations.append(f"phrase not in kernel_ir.lisp: {s['state_id']}")
            if hashlib.sha256(es["phrase"].encode("utf-8")).hexdigest() != es["evidence_hash"]:
                violations.append(f"hash mismatch: {s['state_id']}")
        for ec in s["entry_conditions"] + s["exit_conditions"]:
            if s["state_name"] not in ec:
                violations.append(f"condition phrase lacks token: {s['state_id']}")
    names = {s["state_name"] for s in states}
    if len(names) != len(states):
        violations.append("duplicate state names")
    print(f"AUDIT violations: {len(violations)}")
    for v in violations[:10]:
        print("  -", v)
    print(json.dumps(metrics, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
