#!/usr/bin/env python3
"""DM6 predicate adjudication — canonical predicate semantics inventory.

Inputs: results/dm5/kernel_ir.lisp + kernel_ir_manifest.json (80 kernel IR nodes).
Groups nodes by verbatim predicate token (DM3 extraction tokens only).

DO_NOT honored: no implementations, no code, no state machines, no inferred
behavior / execution order / dependencies. SEMANTIC_STATUS is decided by a
documented lexical rule over the node's own assertion evidence:

  token must_not  (ProhibitionFact): forbidden-marker in assertion -> EXPLICIT, else AMBIGUOUS
  token authorize (AuthorizationFact): authority scope marker present -> PARTIAL
      (scope is explicit in evidence, but runtime enforcement/state semantics
      are absent from evidence; not invented)
  token must      (RequirementFact): evaluative-ambiguity marker present -> AMBIGUOUS, else PARTIAL
  token defines   (DefinitionFact): UNDEFINED — declarative definition,
      execution semantics absent from evidence
  any other token -> UNDEFINED

Predicate SEMANTIC_STATUS = worst status across its nodes
(EXPLICIT < PARTIAL < AMBIGUOUS < UNDEFINED).
Predicate classification = dominant node classification (DM4C-derived rule:
ProhibitionFact->prohibition, AuthorizationFact->authorization,
class I8->validation, I4->safety, I5->provenance, I6->uniqueness,
I2->consistency, I7->unknown).

Termination: every manifest node lands in exactly one predicate group;
sum(occurrence_count) == 80.

Run from experiment root:  python3 tools/dm6_predicates.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

EXP = Path(".")
IR = EXP / "results/dm5/kernel_ir.lisp"
MANIFEST = EXP / "results/dm5/kernel_ir_manifest.json"
OUT_DIR = EXP / "results/dm6"

FORBIDDEN_MARKERS = ["してはならない", "禁止"]
AUTHORITY_MARKERS = ["権限", "認可", "承認主体", "authority", "職務分離", "境界"]
AMBIGUITY_MARKERS = ["安全", "適切", "妥当", "十分", "合理", "過度", "明確"]

CLASS_BY_DM4C = {"I8 Validation": "validation", "I4 Safety": "safety",
                 "I5 Provenance": "provenance", "I6 Identity": "uniqueness",
                 "I2 Consistency": "consistency", "I7 Determinism": "unknown",
                 "I1 Structural": "unknown", "I3 Authority": "authorization"}

STATUS_RANK = {"EXPLICIT": 0, "PARTIAL": 1, "AMBIGUOUS": 2, "UNDEFINED": 3}


def node_status(n, dm4c_iv) -> tuple[str, str]:
    """(classification, semantic_status) — lexical rules over evidence only."""
    tok = n["predicate_token"]
    ev = n["assertion"]
    dm_class = dm4c_iv["class"]
    if tok == "must_not":
        cls = "prohibition"
        status = "EXPLICIT" if any(m in ev for m in FORBIDDEN_MARKERS) else "AMBIGUOUS"
    elif tok == "authorize":
        cls = "authorization"
        status = "PARTIAL" if any(m in ev or m.lower() in ev.lower()
                                  for m in AUTHORITY_MARKERS) else "AMBIGUOUS"
    elif tok == "must":
        cls = CLASS_BY_DM4C.get(dm_class, "unknown")
        status = "AMBIGUOUS" if any(m in ev for m in AMBIGUITY_MARKERS) else "PARTIAL"
    elif tok == "defines":
        cls = "consistency"
        status = "UNDEFINED"
    else:
        cls = CLASS_BY_DM4C.get(dm_class, "unknown")
        status = "UNDEFINED"
    return cls, status


def main() -> int:
    man = json.loads(MANIFEST.read_text())
    nodes = man["nodes"]
    inv = json.loads((EXP / "results/dm4c/invariant_inventory.json").read_text())
    dm4c_by_id = {iv["invariant_id"]: iv for iv in inv["invariants"]}

    ir_text = IR.read_text()
    # cross-check manifest tokens against IR forms (:predicate slot present per node)
    for n in nodes:
        if f':predicate {n["predicate_token"]}' not in ir_text:
            sys.exit(f"FATAL: predicate token {n['predicate_token']} not in IR for {n['invariant_id']}")
        if f':id "{n["invariant_id"]}"' not in ir_text:
            sys.exit(f"FATAL: node id {n['invariant_id']} not in IR")

    groups = {}
    for n in nodes:
        dm4c_iv = dm4c_by_id[n["invariant_id"]]
        cls, status = node_status(n, dm4c_iv)
        g = groups.setdefault(n["predicate_token"], {"nodes": [], "classes": Counter(),
                                                     "statuses": Counter(),
                                                     "steps": set(), "facts": [],
                                                     "phrases": []})
        g["nodes"].append({"invariant_id": n["invariant_id"], "ir_kind": n["ir_kind"],
                           "class": dm4c_iv["class"], "enforcement": n["enforcement"],
                           "classification": cls, "semantic_status": status,
                           "assertion": n["assertion"]})
        g["classes"][cls] += 1
        g["statuses"][status] += 1
        g["steps"].update(n["source_steps"])
        g["facts"].extend(n["supporting_facts"])
        if n["assertion"] not in g["phrases"]:
            g["phrases"].append(n["assertion"])

    predicates = []
    for i, tok in enumerate(sorted(groups), start=1):
        g = groups[tok]
        pred_status = max(g["statuses"], key=lambda s: STATUS_RANK[s])
        maxc = max(g["classes"].values())
        pred_class = next(c for c in sorted(g["classes"]) if g["classes"][c] == maxc)
        predicates.append({
            "predicate_id": f"PRED-{i:03d}",
            "predicate_token": tok,
            "occurrence_count": len(g["nodes"]),
            "classification": pred_class,
            "classification_distribution": dict(sorted(g["classes"].items())),
            "semantic_status": pred_status,
            "node_status_distribution": dict(sorted(g["statuses"].items())),
            "source_nodes": [n["invariant_id"] for n in sorted(g["nodes"], key=lambda x: x["invariant_id"])],
            "source_steps": sorted(g["steps"]),
            "supporting_facts": sorted(set(g["facts"])),
            "evidence_phrases": g["phrases"],
            "nodes": sorted(g["nodes"], key=lambda x: x["invariant_id"]),
        })

    total_nodes = sum(p["occurrence_count"] for p in predicates)
    if total_nodes != len(nodes):
        sys.exit(f"FATAL: termination violated: grouped {total_nodes} != {len(nodes)} nodes")

    pred_status_counts = Counter(p["semantic_status"] for p in predicates)
    out = {
        "schema_version": "chron-llm/dm6-predicate-inventory/1",
        "generated_at": "2026-11-23",
        "inputs": {
            "kernel_ir": "results/dm5/kernel_ir.lisp",
            "kernel_ir_manifest": "results/dm5/kernel_ir_manifest.json",
            "dm4c_inventory": "results/dm4c/invariant_inventory.json",
        },
        "unique_predicates": len(predicates),
        "total_nodes": total_nodes,
        "predicates": predicates,
        "metrics": {
            "unique_predicates": len(predicates),
            "explicit_count": pred_status_counts["EXPLICIT"],
            "partial_count": pred_status_counts["PARTIAL"],
            "ambiguous_count": pred_status_counts["AMBIGUOUS"],
            "undefined_count": pred_status_counts["UNDEFINED"],
            "node_status_counts": dict(sorted(Counter(n["semantic_status"]
                                                      for p in predicates for n in p["nodes"]).items())),
            "classification_counts": dict(sorted(Counter(p["classification"] for p in predicates).items())),
            "termination": "all kernel IR nodes grouped into predicate inventory",
            "verification": "sum(occurrence_count) == manifest node count == 80",
        },
        "forbidden_constraints_honored": {
            "create_implementations": False, "create_code": False,
            "create_state_machines": False, "infer_behavior": False,
            "infer_execution_order": False, "infer_dependencies": False,
        },
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "predicate_inventory.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")

    catalog_rows = []
    for p in predicates:
        catalog_rows.append(f"""## {p['predicate_id']} — token `{p['predicate_token']}`
- occurrence_count: {p['occurrence_count']}  classification: {p['classification']}  SEMANTIC_STATUS: {p['semantic_status']}
- classification distribution: {json.dumps(p['classification_distribution'], ensure_ascii=False)}
- node status distribution: {json.dumps(p['node_status_distribution'], ensure_ascii=False)}
- source nodes: {len(p['source_nodes'])} (see predicate_inventory.json for full list)
- source steps: {len(p['source_steps'])} distinct
- supporting facts: {len(p['supporting_facts'])}
- distinct evidence phrases: {len(p['evidence_phrases'])}
""")
    catalog = f"""# DM6 Predicate Catalog

Date: 2026-11-23 | Lexical adjudication over kernel IR evidence; no implementations, no code, no inferred behavior/order/dependencies.

## Method
Nodes grouped by verbatim DM3 predicate token. Per-node SEMANTIC_STATUS by documented lexical rule:
- must_not: forbidden marker (してはならない|禁止) in assertion -> EXPLICIT, else AMBIGUOUS
- authorize: authority scope marker present -> PARTIAL (scope explicit in evidence; runtime enforcement/state semantics absent, not invented)
- must: evaluative-ambiguity marker (安全|適切|妥当|十分|合理|過度|明確) -> AMBIGUOUS, else PARTIAL
- defines: UNDEFINED — declarative definition, execution semantics absent
Predicate status = worst status across nodes. Classification = dominant node classification (DM4C-derived rule).

Every predicate traces to source nodes / steps / supporting facts / evidence phrases
(predicate_inventory.json). No node lacks provenance.

{chr(10).join(catalog_rows)}
"""
    (OUT_DIR / "predicate_catalog.md").write_text(catalog)

    m = out["metrics"]
    freq = f"""# DM6 Predicate Frequency Report

Date: 2026-11-23

| predicate token | occurrences | classification | SEMANTIC_STATUS |
|---|---|---|---|
{chr(10).join('| ' + p['predicate_token'] + ' | ' + str(p['occurrence_count']) + ' | ' + p['classification'] + ' | ' + p['semantic_status'] + ' |' for p in predicates)}

## Metrics
| metric | value |
|---|---|
| unique_predicates | {m['unique_predicates']} |
| explicit_count | {m['explicit_count']} |
| partial_count | {m['partial_count']} |
| ambiguous_count | {m['ambiguous_count']} |
| undefined_count | {m['undefined_count']} |

Node-level status counts: {json.dumps(m['node_status_counts'], ensure_ascii=False)}

TERMINATION: {m['termination']} — {m['verification']}.
"""
    (OUT_DIR / "predicate_frequency_report.md").write_text(freq)
    print(json.dumps(m, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
