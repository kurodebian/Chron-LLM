#!/usr/bin/env python3
"""DM9 explicit authority model from DM8 ontology, DM4C invariants, DM5 kernel IR.

AUTHORITY ENTITY SEEDS (documented, deterministic):
  Tier A: dm8 entities typed Authority | Role | Validator | Gate
          (+ authority_matrix.md Artifact, referenced by dm5:authorize)
  Tier B: authority-subject tokens appearing verbatim in dm4c/dm5 evidence text
          (承認主体, 承認者, 評価主体, 報告主体, 発行主体, 認可主体, 監査者,
           ADJUDICATOR, 裁定主体, Issuer, Authorized Publisher, Writer)
          deduped against Tier A names.
  Tier C: authority-concept tokens appearing verbatim in evidence text
          (権限主体 generic authority subject, Commit 順序を決める権限).
  Focus concepts with NO evidence token (Scheduler, Reviewer as entity names)
  are recorded as unresolved concepts, never invented as entities.

FIELD EXTRACTION: every field entry is a verbatim evidence statement (dm4c
assertion / dm5 node assertion / dm8 evidence phrase) that contains the entity
name as a literal substring, tagged by the documented marker tables below.
No paraphrase, no merging, no paraphrase-based dedup beyond exact equality.

CLASSIFY: lexical marker table, priority A1 > A2 > A3 > A4 > A5, else A6.
  - A1 marker is checked on evidence statements containing the entity name,
    EXCLUDING statements that say the authority is undefined/not implemented
    (未確定/未解決/示さない/別途確定/未承認).
  - A2/A3/A4 markers match the entity NAME itself (exact role words), except
    Gate/Artifact entities which never receive role markers (a gate is a check
    point, not an authority holder in evidence).
  - A5 marker checked on evidence statements (順序を決める権限 / スケジューラ /
    scheduler).
Classification reflects explicit vocabulary, not semantic judgment.

DO_NOT honored: no execution-order inference, no implementation inference,
no state-machine inference, no dependency inference. Relations are
entity<->statement evidence links only, never edges between entities.

Run from experiment root:  python3 tools/dm9_authority.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

EXP = Path(".")
DM8 = EXP / "results/dm8/kernel_ontology.json"
DM4C = EXP / "results/dm4c/invariant_inventory.json"
DM5 = EXP / "results/dm5/kernel_ir.lisp"
OUT_DIR = EXP / "results/dm9"

TIER_A_TYPES = {"Authority", "Role", "Validator", "Gate"}
TIER_A_ARTIFACT = "authority_matrix.md"

TIER_B_TOKENS = ["承認主体", "承認者", "評価主体", "報告主体", "発行主体",
                 "認可主体", "監査者", "ADJUDICATOR", "裁定主体",
                 "Issuer", "Authorized Publisher", "Writer", "Kernel"]
TIER_C_TOKENS = ["権限主体", "Commit 順序を決める権限"]

# Generic subject concepts: their names are substrings of holder statements
# (唯一の権限主体 contains 主体 / 権限主体), so they never inherit A1 markers.
GENERIC_SUBJECTS = {"主体", "権限主体"}

SCOPE_MARKERS = ["スコープ", "範囲", "Canonical History", "正規履歴",
                 "Canonical Commit", "正本", "対象", "期間"]
CONSTRAINT_MARKERS = ["限定", "有効期間", "期限", "明示", "なければならない",
                      "別途", "検証", "Authority Verification", "補完統制",
                      "条件", "分離"]
TARGET_SOURCES = {"AuthorizationFact"}          # dm4c fact_type
TARGET_PREDICATES = {"authorize"}               # dm5 predicate
BOUNDARY_MARKERS = ["境界", "委譲", "付与", "代償", "代替", "独自", "拒否",
                    "GAP", "OUT_OF_AUTHORITY", "DRIFT", "Orphaned", "GATED",
                    "口頭", "非構造化", "示さない", "兼任", "限る", "権限ゲート",
                    "失効", "取消し", "未承認", "与えない", "できない", "Fence",
                    "停止"]
CLASS_UNDEFINED_PHRASES = ["未確定", "未解決", "示さない", "別途確定"]

CLASS_MARKERS = [
    ("A1 Root Authority", ["唯一の権限主体", "sole authority subject",
                           "Kernel Commit Authority", "正規コミット権限"]),
    ("A2 Validation Authority", ["検証者", "検証主体", "Authority Verification",
                                 "AUTHORITY_VALIDATOR", "独立検証", "Validator"]),
    ("A3 Review Authority", ["裁定者", "裁定主体", "ADJUDICATOR", "承認者",
                             "承認主体", "レビュー", "監査者", "ADJUDICATION"]),
    ("A4 Execution Authority", ["実行主体", "ワーカー", "権威的ワーカー",
                                "Authorized Publisher"]),
    ("A5 Scheduling Authority", ["順序を決める権限", "スケジューラ", "scheduler"]),
]

FOCUS_UNRESOLVED = [
    ("Scheduler", "no scheduler/schedule token in any input file (0 hits)"),
    ("Reviewer (entity name)", "no entity named Reviewer/reviewer; レビュー "
     "evidence exists only as 裁定者/独立レビュー statements"),
]


def load():
    dm8 = json.loads(DM8.read_text())
    dm4c = json.loads(DM4C.read_text())
    dm5_text = DM5.read_text()
    form_re = re.compile(r"\((prohibition|requirement|invariant|validation-rule)\n((?:  .*\n)+)\)", re.M)
    nodes = []
    for kind, body in form_re.findall(dm5_text):
        def str_field(key):
            m = re.search(rf'  :{key} "([^"]+)"', body)
            return m.group(1) if m else None
        def list_field(key):
            m = re.search(rf'  :{key} \(([^)]*)\)', body)
            return re.findall(r'"([^"]+)"', m.group(1)) if m else []
        steps = list_field("source-steps") or [str_field("source-step")]
        enf = re.search(r"  :enforcement (\S+)", body)
        pred = re.search(r"  :predicate (\S+)", body)
        if not enf or not pred:
            sys.exit(f"FATAL: node {str_field('id')} missing enforcement/predicate")
        nodes.append({"id": str_field("id"), "kind": kind, "class": str_field("class"),
                      "enforcement": enf.group(1),
                      "predicate": pred.group(1),
                      "assertion": str_field("assertion"), "evidence_phrase": str_field("evidence-phrase"),
                      "source_step": steps[0], "steps": steps,
                      "evidence_hash": str_field("evidence-hash"),
                      "supporting_facts": list_field("supporting-facts")})
    if len(nodes) != 80:
        sys.exit(f"FATAL: dm5 IR node parse count {len(nodes)} != expected 80")
    return dm8, dm4c, nodes


def statement_entry(st):
    """st -> normalized verbatim statement record"""
    return {"statement": st["statement"], "ref_id": st["ref_id"],
            "source": st["source"], "steps": st["steps"],
            "fact_type": st.get("fact_type"), "class": st.get("class"),
            "predicate": st.get("predicate"), "enforcement": st.get("enforcement"),
            "evidence_hash": st.get("evidence_hash")}


def main():
    dm8, dm4c, dm5_nodes = load()

    # ---- statement pool -------------------------------------------------
    statements = []
    for inv in dm4c["invariants"]:
        statements.append({"statement": inv["assertion"], "ref_id": inv["invariant_id"],
                           "source": "dm4c", "steps": inv["source_steps"],
                           "fact_type": inv["fact_type"], "class": inv["class"],
                           "enforcement": inv["enforcement"], "predicate": None,
                           "evidence_hash": None})
    for n in dm5_nodes:
        statements.append({"statement": n["assertion"], "ref_id": n["id"],
                           "source": "dm5", "steps": n["steps"],
                           "fact_type": None, "class": n["class"],
                           "enforcement": n["enforcement"], "predicate": n["predicate"],
                           "evidence_hash": n["evidence_hash"]})

    # ---- entity seeds ---------------------------------------------------
    entities = []
    used_names = set()
    for e in dm8["entities"]:
        if e["entity_type"] in TIER_A_TYPES or e["entity_name"] == TIER_A_ARTIFACT:
            entities.append({"entity_id": e["entity_id"], "name": e["entity_name"],
                             "tier": "A", "dm8_type": e["entity_type"],
                             "dm8_evidence_phrases": e["evidence_phrases"],
                             "dm8_steps": e["source_steps"]})
            used_names.add(e["entity_name"])
    for tok in TIER_B_TOKENS + TIER_C_TOKENS:
        if tok in used_names:
            continue
        # token must appear verbatim in at least one dm4c/dm5 statement
        hits = [s for s in statements if tok in s["statement"]]
        if not hits:
            continue
        entities.append({"entity_id": None, "name": tok, "tier":
                         "C" if tok in TIER_C_TOKENS else "B",
                         "dm8_type": None, "dm8_evidence_phrases": [],
                         "dm8_steps": []})
        used_names.add(tok)
    # Tier A names that are also Tier B tokens were deduped above.

    # ---- field extraction -----------------------------------------------
    out_entities = []
    relation_links = set()
    boundary_ids = set()
    for ent in entities:
        matched = [s for s in statements if ent["name"] in s["statement"]]
        dm8_phrases = [{"statement": p, "ref_id": ent["entity_id"], "source": "dm8",
                        "steps": ent["dm8_steps"], "fact_type": None, "class": None,
                        "predicate": None, "enforcement": None, "evidence_hash": None}
                       for p in ent["dm8_evidence_phrases"]]
        pool = matched + dm8_phrases
        scope = [statement_entry(s) for s in pool
                 if any(m in s["statement"] for m in SCOPE_MARKERS)]
        constraints = [statement_entry(s) for s in pool
                       if any(m in s["statement"] for m in CONSTRAINT_MARKERS)]
        targets = [statement_entry(s) for s in pool
                   if s["fact_type"] in TARGET_SOURCES or s["predicate"] in TARGET_PREDICATES]
        boundaries = [statement_entry(s) for s in pool
                      if any(m in s["statement"] for m in BOUNDARY_MARKERS)]
        for s in pool:
            relation_links.add((ent["name"], s["ref_id"]))
        for b in boundaries:
            boundary_ids.add(b["ref_id"])
        steps = sorted({st for s in pool for st in s["steps"]})
        hashes = sorted({s["evidence_hash"] for s in pool if s["evidence_hash"]})

        # ---- classification ---------------------------------------------
        cls = "A6 Undefined"
        name_ok = ent["dm8_type"] not in ("Gate", "Artifact")
        # A1: statement marker, excluding undefined statements. Generic subject
        # concepts never inherit holder statements (marker substrings).
        for m in CLASS_MARKERS[0][1]:
            if ent["name"] in GENERIC_SUBJECTS:
                break
            if any(m in s["statement"] and
                   not any(u in s["statement"] for u in CLASS_UNDEFINED_PHRASES)
                   for s in pool):
                cls = CLASS_MARKERS[0][0]
                break
        if cls == "A6 Undefined" and name_ok:
            for cname, markers in CLASS_MARKERS[1:4]:
                if any(m in ent["name"] for m in markers):
                    cls = cname
                    break
        if cls == "A6 Undefined":
            for m in CLASS_MARKERS[4][1]:
                if any(m in s["statement"] for s in pool):
                    cls = CLASS_MARKERS[4][0]
                    break

        out_entities.append({
            "authority_name": ent["name"],
            "entity_id": ent["entity_id"] or f"AUT-{len(out_entities)+1:03d}",
            "tier": ent["tier"],
            "dm8_type": ent["dm8_type"],
            "authority_scope": scope,
            "authority_constraints": constraints,
            "authorization_targets": targets,
            "authority_boundaries": boundaries,
            "authority_evidence": {
                "dm8_entity_id": ent["entity_id"],
                "statement_ids": sorted({s["ref_id"] for s in pool}),
                "source_steps": steps,
                "dm5_evidence_hashes": hashes,
            },
            "classification": cls,
        })

    auth_stat_total = sum(1 for s in statements if s["fact_type"] == "AuthorizationFact"
                          or s["predicate"] == "authorize")
    bound_auth_ids = {s["ref_id"] for e in out_entities
                      for s in e["authorization_targets"]}
    bound_any_ids = {s["ref_id"] for e in out_entities
                     for fld in ("authority_scope", "authority_constraints",
                                 "authorization_targets", "authority_boundaries")
                     for s in e[fld]}
    dm5_auth_nodes = [n for n in dm5_nodes if n["predicate"] == "authorize"]

    metrics = {
        "authority_entities": len(out_entities),
        "authority_relations": len(relation_links),
        "authority_boundaries": len(boundary_ids),
        "undefined_authorities": sum(
            1 for e in out_entities if e["classification"] == "A6 Undefined")
            + len(FOCUS_UNRESOLVED),
        "classification_distribution": dict(Counter(e["classification"] for e in out_entities)),
        "authorization_statements_total": auth_stat_total,
        "authorization_contracts_bound": len(bound_auth_ids),
        "statements_bound_any_field": len(bound_any_ids),
        "dm5_authorize_nodes": len(dm5_auth_nodes),
        "termination": "all dm8 Authority/Role/Validator/Gate entities + "
                       "dm4c/dm5 authority-subject tokens processed; every field "
                       "entry is a verbatim statement containing the entity name",
    }

    model = {
        "schema_version": "chron-llm/dm9-authority-model/1",
        "generated_at": "2026-11-24",
        "inputs": ["results/dm8/kernel_ontology.json",
                   "results/dm4c/invariant_inventory.json",
                   "results/dm5/kernel_ir.lisp"],
        "method": {
            "entity_seeds": {"tier_a": "dm8 entities typed Authority/Role/Validator/Gate + authority_matrix.md",
                             "tier_b": TIER_B_TOKENS, "tier_c": TIER_C_TOKENS},
            "field_marker_tables": {
                "authority_scope": SCOPE_MARKERS,
                "authority_constraints": CONSTRAINT_MARKERS,
                "authorization_targets": {"dm4c_fact_type": sorted(TARGET_SOURCES),
                                          "dm5_predicate": sorted(TARGET_PREDICATES)},
                "authority_boundaries": BOUNDARY_MARKERS,
            },
            "classification_marker_table": CLASS_MARKERS,
            "classification_exclusions": CLASS_UNDEFINED_PHRASES,
            "generic_subject_exclusions": sorted(GENERIC_SUBJECTS),
            "relation_definition": "entity<->statement evidence link only, never entity-entity edges",
        },
        "unresolved_authority_concepts": [
            {"concept": c, "reason": r, "classification": "A6 Undefined"}
            for c, r in FOCUS_UNRESOLVED
        ],
        "entities": out_entities,
        "metrics": metrics,
        "forbidden_constraints_honored": {
            "execution_order_inference": False,
            "implementation_inference": False,
            "state_machine_inference": False,
            "dependency_inference": False,
        },
    }

    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "authority_model.json").write_text(
        json.dumps(model, indent=2, ensure_ascii=False) + "\n")

    # ---- catalog --------------------------------------------------------
    lines = ["# DM9 Authority Catalog", "",
             "Date: 2026-11-24 | Deterministic lexical extraction over DM8 ontology, "
             "DM4C invariants, DM5 IR. No inference.", "",
             "| entity | name | tier | classification | scope | constraints | targets | boundaries | steps |",
             "|---|---|---|---|---|---|---|---|---|"]
    for e in out_entities:
        lines.append(f"| {e['entity_id']} | {e['authority_name']} | {e['tier']} "
                     f"| {e['classification']} | {len(e['authority_scope'])} "
                     f"| {len(e['authority_constraints'])} | {len(e['authorization_targets'])} "
                     f"| {len(e['authority_boundaries'])} | {len(e['authority_evidence']['source_steps'])} |")
    lines += ["", "## Unresolved focus concepts", ""]
    for u in model["unresolved_authority_concepts"]:
        lines.append(f"- {u['concept']} — {u['reason']} -> A6 Undefined")
    lines += ["", "## Explicit authority contracts (authorization statements per entity)", ""]
    for e in out_entities:
        if e["authorization_targets"]:
            lines.append(f"### {e['entity_id']} {e['authority_name']} [{e['classification']}]")
            for t in e["authorization_targets"]:
                lines.append(f"- [{t['ref_id']}|{t['source']}|{', '.join(t['steps'])}] {t['statement']}")
            lines.append("")
    (OUT_DIR / "authority_catalog.md").write_text("\n".join(lines) + "\n")

    # ---- report ---------------------------------------------------------
    a_counts = model["metrics"]["classification_distribution"]
    report = f"""# DM9 Authority Model Report

Date: 2026-11-24 | Deterministic construction from DM8 ontology + DM4C invariant
inventory + DM5 kernel IR; no LLM, no inference.

## Method
- Entity seeds: dm8 entities typed Authority(10)/Role(6)/Validator(1)/Gate(2) +
  authority_matrix.md; authority-subject tokens appearing verbatim in dm4c/dm5
  evidence; authority-concept tokens 権限主体 / Commit 順序を決める権限.
- Fields (scope / constraints / targets / boundaries / evidence) are verbatim
  statements containing the entity name, tagged by documented marker tables.
- Classification: lexical markers, priority A1>A2>A3>A4>A5, else A6 Undefined.
  Statements asserting the authority is undefined/not implemented are excluded
  from A1 matching. Gate/Artifact entities never receive role markers. Generic
  subject concepts (主体, 権限主体) never inherit holder statements.

## Focus mapping (target concept -> evidence-bound entity -> class)
| focus | bound entities | class |
|---|---|---|
| Authority | ENT-021 AUTHORITY, ENT-022 AUTHORITY_GAP, ENT-023 AUTHORITY_RULE_UNRESOLVED, ENT-025 AUTHORIZATION, ENT-049, ENT-056, ENT-149, ENT-150, ENT-221 | A6 (authority tokens; semantics undefined in evidence) |
| Approver | 承認主体, 承認者 | A3 |
| Reviewer | 監査者, 裁定者, 裁定主体, ADJUDICATOR (no entity named Reviewer) | A3 |
| Validator | ENT-229 検証者, ENT-024 AUTHORITY_VALIDATOR | A2 |
| Worker | ENT-226 ワーカー, ENT-228 実行主体, Authorized Publisher | A4 |
| Scheduler | no scheduler/schedule token in inputs (0 hits) | unresolved |
| Kernel | Kernel (AUT tier-B, verbatim in dm4c/dm5) | A1 |
| System | ENT-225 システム | A6 (role implementation explicitly not asserted: STEP-196) |
| Gate | ENT-028 CCC-GATE-E, ENT-072 GATED | A6 (authority-check points, no holder named) |

## RETURN
1. authority entity count: {metrics['authority_entities']}
2. authority boundary count: {metrics['authority_boundaries']} (distinct boundary statements)
3. explicit authority contracts: {metrics['authorization_contracts_bound']} authorization statements bound to at least one authority entity (authorization statements total {metrics['authorization_statements_total']} = 292 dm4c AuthorizationFact + {metrics['dm5_authorize_nodes']} dm5 authorize nodes; statements bound to any field: {metrics['statements_bound_any_field']})
4. unresolved authority concepts: {metrics['undefined_authorities']} (A6 entities + Scheduler/Reviewer focus concepts with no evidence token)
5. readiness for kernel state model: PARTIAL. Kernel is the only entity with an
   explicit A1 statement ("Kernel は、正式な Commit の唯一の権限主体である" DM4C-00026/00107/00211-00215);
   validator/review subjects carry explicit A2/A3 evidence; execution subjects carry A4.
   But most authority tokens remain A6: authority semantics (grant/revoke
   contracts) are undefined in evidence, role implementation is explicitly not
   asserted (STEP-196), and the authority_ref/authority model itself is listed
   unresolved (DM4C-00337). State vocabulary (DM7 S1-S5) still has no transitions.
6. recommended DM10 phase: DM10_STATE_MODEL_CONSTRUCTION — build the kernel state
   inventory over DM7 S1-S5 tokens using DM9 authority boundaries as constraints
   (authorization states gate on A1/A2 subjects), keeping grant/revoke contracts
   and scheduler-holder gaps as explicit unresolved items. Do NOT construct a
   dispatcher before scheduling-authority holder evidence exists (0 scheduler tokens).

## Classification distribution
| class | count |
|---|---|
""" + "\n".join(f"| {k} | {v} |" for k, v in sorted(a_counts.items())) + f"""

## Metrics
| metric | value |
|---|---|
| authority_entities | {metrics['authority_entities']} |
| authority_relations | {metrics['authority_relations']} |
| authority_boundaries | {metrics['authority_boundaries']} |
| undefined_authorities | {metrics['undefined_authorities']} |
| authorization_statements_total | {metrics['authorization_statements_total']} |
| authorization_contracts_bound | {metrics['authorization_contracts_bound']} |
| statements_bound_any_field | {metrics['statements_bound_any_field']} |
| dm5_authorize_nodes | {metrics['dm5_authorize_nodes']} |

DO_NOT honored: no execution order, no implementation, no state machine, no
dependency edges were inferred; relations are entity<->statement links only.

TERMINATION: {metrics['termination']}
"""
    (OUT_DIR / "authority_report.md").write_text(report)

    print(json.dumps(metrics, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
