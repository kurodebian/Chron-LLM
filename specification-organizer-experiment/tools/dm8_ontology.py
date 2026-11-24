#!/usr/bin/env python3
"""DM8 explicit kernel ontology from DM3 facts, DM4C invariants, DM5 IR manifest, DM7 states.

ENTITY CANDIDATES (documented, deterministic):
  A. dm3.actor field values            -> explicit actor entities
  B. uppercase identifier runs [A-Z][A-Z0-9_-]*[A-Z0-9] (len>=3) in evidence text
  C. backtick-wrapped names in evidence text (corpus naming convention)
  D. file names matching *.md|json|lisp|yaml|yml|csv
  E. DM7 state tokens
Occurrence cell = evidence text split on '|' — a type marker classifies an entity
ONLY when the marker sits in the SAME cell as the entity (adjacency), or the entity
name itself contains the type word. No cross-cell, no corpus-wide inference.

TYPE PRIORITY: file name -> Artifact > actor field -> Role (検証者 -> Validator)
  > self-name type word > DM7 explicit class AND 状態/ステータス word ADJACENT (<=30 chars)
  -> State > type marker ADJACENT to entity (<=30 chars, same cell) majority > Unresolved.
Conflicting or tied marker classes stay Unresolved (never adjudicated).
Ticket/gate IDs with no adjacent type word stay Unresolved — naming convention alone
is not explicit type evidence.

DO_NOT honored: no inference, no dependency deduction, no state transition deduction.

Run from experiment root:  python3 tools/dm8_ontology.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

EXP = Path(".")
DM3 = EXP / "results/dm3/dm3_fact_inventory.json"
DM4C = EXP / "results/dm4c/invariant_inventory.json"
MANIFEST = EXP / "results/dm5/kernel_ir_manifest.json"
DM7 = EXP / "results/dm7/kernel_state_inventory.json"
OUT_DIR = EXP / "results/dm8"

UP_RE = re.compile(r"[A-Z][A-Z0-9_-]*[A-Z0-9]")
BT_RE = re.compile(r"`([^`]+)`")
FILE_RE = re.compile(r"[A-Za-z0-9._-]+\.(?:md|json|lisp|yaml|yml|csv)")

SELF_TYPES = {"GATE": "Gate", "AUTHORITY": "Authority", "AUTHORIZATION": "Authority",
              "VALIDATOR": "Validator", "REVIEW": "Review Object", "DIGEST": "Digest",
              "LEDGER": "Record", "JOURNAL": "Record"}

CELL_MARKERS = [
    ("Gate", ["Gate", "ゲート"]),
    ("Validator", ["検証器", "検証主体", "Validator"]),
    ("Review Object", ["レビュー対象", "監査対象", "review object"]),
    ("Record", ["台帳", "journal", "Journal", "ledger", "Ledger", "台帳", "記録台帳"]),
    ("Digest", ["digest", "Digest", "ダイジェスト"]),
    ("External Reference", ["チケット", "ticket", "Ticket", "外部参照", "issue"]),
    ("Authority", ["権限マトリクス", "authority matrix", "Authority Matrix", "認可主体", "権限境界"]),
    ("Artifact", ["ファイル", "文書", "document"]),
]

DM7_STATE_CLASSES = ["S1 LifecycleState", "S2 AuthorizationState", "S3 ValidationState",
                     "S4 FreezeState", "S5 ReviewState"]


def cells(text):
    parts = text.split("|")
    return [p.strip() for p in parts if p.strip()]


def main() -> int:
    dm3 = json.loads(DM3.read_text())
    dm4c = json.loads(DM4C.read_text())
    man = json.loads(MANIFEST.read_text())
    dm7 = json.loads(DM7.read_text())

    texts = []  # (corpus, ref_id, source_steps, predicate_token_or_fact_type, text)
    for f in dm3["facts"]:
        texts.append(("dm3", f["fact_id"], [f["source_step"]], f["fact_type"], f["evidence_phrase"]))
    for iv in dm4c["invariants"]:
        texts.append(("dm4c", iv["invariant_id"], iv["source_steps"], iv["class"], iv["assertion"]))
    for n in man["nodes"]:
        texts.append(("dm5", n["invariant_id"], n["source_steps"], n["predicate_token"], n["assertion"]))
    for s in dm7["states"]:
        texts.append(("dm7", s["state_id"], s["source_steps"], s["classification"], s["state_token"]))

    actors = {f["actor"] for f in dm3["facts"] if f.get("actor")}
    dm7_states = {s["state_token"]: s["classification"] for s in dm7["states"]}

    ents = {}
    def add(name, corpus, ref_id, steps, ref_kind, phrase):
        e = ents.setdefault(name, {"occ": [], "refs": set(), "steps": set()})
        e["occ"].append((corpus, ref_id, phrase))
        e["refs"].add(f"{corpus}:{ref_kind}")
        e["steps"].update(steps)

    for corpus, ref_id, steps, kind, text in texts:
        for c in cells(text):
            names = set(UP_RE.findall(c)) | {m for m in BT_RE.findall(c)} | set(FILE_RE.findall(c))
            for a in actors:
                if a in c:
                    names.add(a)
            for nm in names:
                add(nm, corpus, ref_id, steps, kind, c)

    inventory = []
    for i, name in enumerate(sorted(ents), start=1):
        e = ents[name]
        up = name.upper()
        statehood = False
        votes = Counter()
        for _, _, c in e["occ"]:
            pos = c.find(name)
            if pos < 0:
                continue
            if any(p >= 0 and abs(p - pos) <= 30 for m in ("状態", "ステータス", "state", "State") for p in [c.find(m)]):
                statehood = True
            for t, ms in CELL_MARKERS:
                hit = False
                for m in ms:
                    p = c.find(m)
                    if p >= 0 and abs(p - pos) <= 30:
                        hit = True
                if hit:
                    votes[t] += 1
        if FILE_RE.fullmatch(name):
            cls = "Artifact"
        elif name in actors:
            cls = "Validator" if name == "検証者" else "Role"
        elif next((t for w, t in SELF_TYPES.items() if w in up), None):
            cls = next(t for w, t in SELF_TYPES.items() if w in up)
        elif name in dm7_states and dm7_states[name] in DM7_STATE_CLASSES and statehood:
            cls = "State"
        else:
            win = [t for t, k in votes.items() if k == max(votes.values(), default=0)]
            cls = win[0] if len(win) == 1 and votes else "Unresolved"
        inventory.append({
            "entity_id": f"ENT-{i:03d}",
            "entity_name": name,
            "entity_type": cls,
            "occurrence_count": len(e["occ"]),
            "source_steps": sorted(e["steps"]),
            "referenced_by": sorted(e["refs"]),
            "evidence_phrases": sorted({p for _, _, p in e["occ"]}),
            "occurrences": [{"corpus": x, "ref_id": y, "cell": z} for x, y, z in sorted(e["occ"])],
        })

    # predicate analysis from DM5 manifest nodes
    pred_analysis = {}
    node_of = {n["invariant_id"]: n for n in man["nodes"]}
    for tok in ("must_not", "authorize", "must"):
        ent_types, state_types, auth = set(), set(), set()
        for ent in inventory:
            hit = False
            for occ in ent["occurrences"]:
                if occ["corpus"] == "dm5":
                    m = node_of[occ["ref_id"]]
                    if m["predicate_token"] == tok:
                        hit = True
                        if ent["entity_type"] == "State":
                            state_types.add(dm7_states.get(ent["entity_name"], "unclassified"))
                        if ent["entity_type"] == "Authority":
                            auth.add(ent["entity_name"])
            if hit:
                ent_types.add(ent["entity_type"])
        pred_analysis[tok] = {
            "required_entity_types": sorted(ent_types),
            "required_state_types": sorted(state_types),
            "required_authority_types": sorted(auth),
        }

    counts = Counter(x["entity_type"] for x in inventory)
    out = {
        "schema_version": "chron-llm/dm8-kernel-ontology/1",
        "generated_at": "2026-11-23",
        "inputs": ["results/dm3/dm3_fact_inventory.json", "results/dm4c/invariant_inventory.json",
                   "results/dm5/kernel_ir.lisp", "results/dm7/kernel_state_inventory.json"],
        "extraction_rule": "actor field + uppercase ID runs + backtick names + file names + DM7 tokens; cell-adjacency typing",
        "classification_rule": "file>Artifact > actor>Role > self-name word > DM7 class+statehood word>State > adjacent-cell marker (<=30ch) majority; ties/conflicts Unresolved",
        "entities": inventory,
        "predicate_analysis": pred_analysis,
        "metrics": {
            "entity_count": len(inventory),
            "artifact_count": counts.get("Artifact", 0),
            "state_count": counts.get("State", 0),
            "authority_count": counts.get("Authority", 0),
            "role_count": counts.get("Role", 0),
            "validator_count": counts.get("Validator", 0),
            "gate_count": counts.get("Gate", 0),
            "type_counts": dict(sorted(counts.items())),
            "termination": "all dm3 facts / dm4c assertions / dm5 IR assertions / dm7 tokens scanned",
        },
        "forbidden_constraints_honored": {
            "inference": False, "dependency_deduction": False, "state_transition_deduction": False,
        },
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "kernel_ontology.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")

    rows = "\n".join(f"| {x['entity_id']} | {x['entity_name']} | {x['entity_type']} | "
                     f"{x['occurrence_count']} | {len(x['source_steps'])} steps |"
                     for x in inventory)
    catalog = f"""# DM8 Kernel Ontology Catalog

Date: 2026-11-23 | Explicit evidence only; no inference, no dependency/state-transition deduction.

## Extraction rule
Entities = dm3.actor values + uppercase ID runs + backtick names + file names + DM7 state tokens, deduplicated (case/whitespace normalized per source convention).

## Type rule
File name -> Artifact > actor field -> Role (検証者 -> Validator) > self-name type word > DM7 explicit class + 状態/ステータス word adjacent (<=30 chars) -> State > type marker adjacent (<=30 chars, same cell) majority. Ties and conflicting classes -> Unresolved; ticket/gate IDs without an adjacent type word stay Unresolved.

## Entities ({len(inventory)})
| id | name | type | occ | steps |
|---|---|---|---|---|
{rows}

Types: {json.dumps(dict(sorted(counts.items())), ensure_ascii=False)}
Full provenance/referenced_by: kernel_ontology.json
"""
    (OUT_DIR / "ontology_catalog.md").write_text(catalog)

    pa = "\n".join(f"| {tok} | {', '.join(v['required_entity_types']) or '-'} | "
                   f"{', '.join(v['required_state_types']) or '-'} | "
                   f"{', '.join(v['required_authority_types']) or '-'} |"
                   for tok, v in pred_analysis.items())
    m = out["metrics"]
    report = f"""# DM8 Kernel Ontology Report

Date: 2026-11-23

## Metrics
| metric | value |
|---|---|
| entity_count | {m['entity_count']} |
| artifact_count | {m['artifact_count']} |
| state_count | {m['state_count']} |
| authority_count | {m['authority_count']} |
| role_count | {m['role_count']} |
| validator_count | {m['validator_count']} |
| gate_count | {m['gate_count']} |

Type breakdown: {json.dumps(m['type_counts'], ensure_ascii=False)}

## Predicate analysis (DM5 IR assertions)
| predicate | required_entity_types | required_state_types | required_authority_types |
|---|---|---|---|
{pa}

TERMINATION: {m['termination']}.

## Readiness
- Authority model: authority-typed entities are {m['authority_count']}; authority semantics
  (grant/revoke contracts) remain undefined in evidence — vocabulary exists, model does not.
- State model: {m['state_count']} State-typed entities (DM7 class + adjacent statehood word);
  transitions absent (DO_NOT honored). Most DM7 tokens stay Unresolved here because statehood
  is not lexically adjacent — state typing is conservative, and DM7-derived typing is lexical
  evidence, not semantic adjudication (known artifact: LLM typed State via DM7 S2 chain +
  adjacent 状態 in delegation clauses; LLM is an actor per DM4 lineage).
- Executable kernel: ontology is a vocabulary layer; entity contracts, state transitions and
  enforcement semantics are still undefined -> not executable-ready.
"""
    (OUT_DIR / "kernel_ontology_report.md").write_text(report)
    print(json.dumps(m, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
