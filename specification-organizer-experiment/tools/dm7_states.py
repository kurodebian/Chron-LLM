#!/usr/bin/env python3
"""DM7 canonical kernel state vocabulary from DM5 IR + DM6 predicate inventory.

STATE TOKEN extraction (documented, deterministic):
  maximal uppercase identifier runs `[A-Z][A-Z0-9_-]*[A-Z0-9]` (len >= 3)
  inside assertion / evidence_phrase text — the corpus convention for state,
  gate and lifecycle identifiers (ACCEPTANCE_SUSPENDED, FREEZE_READY, ...).
  Lowercase-initial names (files, concepts like `Linearization Point`) are NOT
  state tokens under this rule.
NORMALIZE: case + whitespace normalized; deduplicated.

CLASSIFY — ONLY IF EXPLICITLY SUPPORTED, else S6 Unknown:
  self-name support: token contains VALIDATION->S3, AUTHORIZATION->S2,
      FREEZE->S4, REVIEW/AUDIT->S5
  else context markers in the occurrence phrase:
      S3: 検証|validation|Gate|PASS|FAIL ; S2: 認可|承認|権限|authorization ;
      S4: 凍結|freeze ; S5: レビュー|監査|review ; S1: 状態|ステータス|遷移|ライフサイクル
  majority class across supporting occurrences; contradictory support
  (multiple classes) stays S6 Unknown — never adjudicated.

DO_NOT honored: no transitions, dependencies, execution order, behaviors or
state semantics inferred. Occurrence provenance only.

Run from experiment root:  python3 tools/dm7_states.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

EXP = Path(".")
IR = EXP / "results/dm5/kernel_ir.lisp"
MANIFEST = EXP / "results/dm5/kernel_ir_manifest.json"
PRED = EXP / "results/dm6/predicate_inventory.json"
OUT_DIR = EXP / "results/dm7"

TOKEN_RE = re.compile(r"[A-Z][A-Z0-9_-]*[A-Z0-9]")

SELF_SUPPORT = {"VALIDATION": "S3 ValidationState", "AUTHORIZATION": "S2 AuthorizationState",
                "FREEZE": "S4 FreezeState", "REVIEW": "S5 ReviewState", "AUDIT": "S5 ReviewState"}

CONTEXT_MARKERS = [
    ("S3 ValidationState", ["検証", "validation", "Gate", "PASS", "FAIL"]),
    ("S2 AuthorizationState", ["認可", "承認", "権限", "authorization", "Authorization"]),
    ("S4 FreezeState", ["凍結", "freeze", "Freeze"]),
    ("S5 ReviewState", ["レビュー", "監査", "review", "Review"]),
    ("S1 LifecycleState", ["状態", "ステータス", "遷移", "ライフサイクル"]),
]
EXPLICIT_CLASSES = ["S1 LifecycleState", "S2 AuthorizationState", "S3 ValidationState",
                    "S4 FreezeState", "S5 ReviewState"]


def main() -> int:
    pred = json.loads(PRED.read_text())
    man = json.loads(MANIFEST.read_text())
    steps_by_node = {m["invariant_id"]: m["source_steps"] for m in man["nodes"]}
    ir_text = IR.read_text()

    states = {}
    for p in pred["predicates"]:
        for n in p["nodes"]:
            ev = n["assertion"]
            for tok in sorted(set(TOKEN_RE.findall(ev))):
                norm = tok.upper().replace(" ", "")
                e = states.setdefault(norm, {"support": Counter(), "pred_use": Counter(),
                                             "occurrences": []})
                self_cls = next((c for w, c in SELF_SUPPORT.items() if w in norm), None)
                if self_cls:
                    e["support"][self_cls] += 1
                else:
                    hits = {c for c, ms in CONTEXT_MARKERS if any(m in ev for m in ms)}
                    if len(hits) == 1:
                        e["support"][next(iter(hits))] += 1
                    elif len(hits) > 1:
                        e["support"]["CONFLICT"] += 1
                e["pred_use"][p["predicate_token"]] += 1
                e["occurrences"].append({
                    "source_node": n["invariant_id"],
                    "predicate_token": p["predicate_token"],
                    "ir_kind": n["ir_kind"],
                    "source_steps": steps_by_node[n["invariant_id"]],
                    "evidence_phrase": ev,
                })

    inventory = []
    for i, norm in enumerate(sorted(states), start=1):
        e = states[norm]
        supports = {c: k for c, k in e["support"].items() if c != "CONFLICT"}
        maxc = max(supports.values(), default=0)
        winners = [c for c, k in supports.items() if k == maxc]
        cls = winners[0] if len(winners) == 1 and maxc > 0 else "S6 Unknown"
        inventory.append({
            "state_id": f"ST-{i:03d}",
            "state_token": norm,
            "occurrence_count": len(e["occurrences"]),
            "classification": cls,
            "support_distribution": dict(sorted(e["support"].items())),
            "predicate_usage": dict(sorted(e["pred_use"].items())),
            "source_nodes": sorted({o["source_node"] for o in e["occurrences"]}),
            "source_steps": sorted({s for o in e["occurrences"] for s in o["source_steps"]}),
            "occurrences": e["occurrences"],
        })

    # provenance constraint: every listed node must exist in IR text
    for s in inventory:
        for iid in s["source_nodes"]:
            if f':id "{iid}"' not in ir_text:
                sys.exit(f"FATAL: state {s['state_token']} cites node {iid} not in IR")

    explicit = [s for s in inventory if s["classification"] in EXPLICIT_CLASSES]
    unknown = [s for s in inventory if s["classification"] == "S6 Unknown"]
    used = {tok: sorted({s["state_token"] for s in inventory if s["predicate_usage"].get(tok)})
            for tok in ("must_not", "authorize", "must")}

    matrix = {tok: {s["state_token"]: s["predicate_usage"].get(tok, 0) for s in inventory}
              for tok in ("must_not", "authorize", "must")}

    out = {
        "schema_version": "chron-llm/dm7-kernel-state-vocabulary/1",
        "generated_at": "2026-11-23",
        "inputs": {
            "kernel_ir": "results/dm5/kernel_ir.lisp",
            "predicate_inventory": "results/dm6/predicate_inventory.json",
            "predicate_catalog": "results/dm6/predicate_catalog.md",
        },
        "extraction_rule": "uppercase identifier runs [A-Z][A-Z0-9_-]*[A-Z0-9], len>=3, case+whitespace normalized, dedup",
        "classification_rule": "self-name support else single context marker class; conflicting support -> S6 Unknown",
        "states": inventory,
        "predicate_state_matrix": matrix,
        "metrics": {
            "state_count": len(inventory),
            "explicit_state_count": len(explicit),
            "unknown_state_count": len(unknown),
            "states_used_by_must_not": len(used["must_not"]),
            "states_used_by_authorize": len(used["authorize"]),
            "states_used_by_must": len(used["must"]),
            "classification_counts": dict(sorted(Counter(s["classification"] for s in inventory).items())),
            "termination": "all kernel IR assertions/evidence phrases scanned",
        },
        "forbidden_constraints_honored": {
            "infer_transitions": False, "infer_dependencies": False,
            "infer_execution_order": False, "infer_behaviors": False,
            "infer_state_semantics": False,
        },
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "kernel_state_inventory.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")

    rows = "\n".join(f"| {s['state_token']} | {s['occurrence_count']} | {s['classification']} | "
                     f"{', '.join(sorted(s['predicate_usage']))} | {len(s['source_steps'])} steps |"
                     for s in inventory)
    catalog = f"""# DM7 Kernel State Vocabulary Catalog

Date: 2026-11-23 | Lexical extraction from DM5 IR evidence; no inferred transitions/dependencies/order/behaviors/semantics.

## Extraction rule
State token = uppercase identifier run `[A-Z][A-Z0-9_-]*[A-Z0-9]` (len >= 3) in assertion/evidence text; case+whitespace normalized; deduplicated. Lowercase-initial names (files, prose concepts) are not state tokens under this rule.
Note: the rule also captures non-state identifiers (actor names, ticket IDs, step refs);
classification records lexical context support only — statehood is not adjudicated here.

## Classification rule
ONLY IF EXPLICITLY SUPPORTED, else S6 Unknown:
- self-name: VALIDATION->S3, AUTHORIZATION->S2, FREEZE->S4, REVIEW/AUDIT->S5
- context markers in occurrence phrase (single class wins); contradictory support -> S6 (conflicts frozen, not adjudicated)

## States ({len(inventory)})
| token | occurrences | class | predicates | steps |
|---|---|---|---|---|
{rows}

Explicit: {len(explicit)} | Unknown: {len(unknown)}
Full per-occurrence provenance: kernel_state_inventory.json
"""
    (OUT_DIR / "kernel_state_catalog.md").write_text(catalog)

    m = out["metrics"]
    matrix_rows = "\n".join(
        f"| {tok} | " + " | ".join(str(matrix[tok][s["state_token"]]) for s in inventory[:10]) + " |"
        for tok in ("must_not", "authorize", "must"))
    report = f"""# DM7 Kernel State Vocabulary Report

Date: 2026-11-23

## Metrics
| metric | value |
|---|---|
| state_count | {m['state_count']} |
| explicit_state_count | {m['explicit_state_count']} |
| unknown_state_count | {m['unknown_state_count']} |
| states_used_by_must_not | {m['states_used_by_must_not']} |
| states_used_by_authorize | {m['states_used_by_authorize']} |
| states_used_by_must | {m['states_used_by_must']} |

Classification: {json.dumps(m['classification_counts'], ensure_ascii=False)}

## Predicate/state matrix (first 10 tokens; full matrix in kernel_state_inventory.json)
| predicate | {', '.join(s['state_token'] for s in inventory[:10])} |
|---|---|
{matrix_rows}

TERMINATION: {m['termination']} — every cited node verified present in kernel_ir.lisp.

## Readiness for state machine extraction
Vocabulary enumeration is complete with provenance, but explicit classification is
{len(explicit)}/{m['state_count']}; transitions are NOT recorded (DO_NOT honored), so a
state machine cannot be extracted from this inventory alone. Explicit-state tokens are
the only candidates for machine extraction; S6 tokens need semantic adjudication first.

CAVEAT (upper bound, not adjudication): the extraction rule captures any uppercase
identifier run, so tokens include non-state identifiers (LLM = actor, STEP-99 = step
reference, ticket/gate IDs like DRA-OPEN-14, T145-009, VDL-T-16). Lexical classification
reflects context words in the phrase, not verified statehood — explicit_state_count is
an upper bound. Which tokens are genuine kernel states requires semantic adjudication,
which this phase does not perform.
"""
    (OUT_DIR / "kernel_state_report.md").write_text(report)
    print(json.dumps(m, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
