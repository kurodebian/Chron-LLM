#!/usr/bin/env python3
"""DM4c invariant system extraction from DM3 facts — actor-independent.

Sources permitted by task: RequirementFact, ProhibitionFact, DefinitionFact,
AuthorizationFact. DependencyFact is excluded (no dependency inference).
No causal inference, no actor inference: actor fields are never read.

Dedup: facts whose evidence_phrase normalizes (case/whitespace) to the same
assertion become one invariant entry aggregating source_steps + supporting_facts.

CLASSIFY is lexical, first-match-wins on the evidence text (marker table
below); fallback is fact_type default. ENFORCE is likewise lexical with
priority runtime > human_review > compile_time > audit.

Confidence = most conservative confidence among supporting facts.
Termination: all 402 DM3 facts accounted for (invariant sources + excluded).

Run from experiment root:  python3 tools/dm4c_invariants.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

EXP = Path(".")
INVENTORY = EXP / "results/dm3/dm3_fact_inventory.json"
DM4_RES = EXP / "results/dm4/dm4_actor_resolution.json"
DM4B_ADJ = EXP / "results/dm4/dm4_actor_adjudication.json"
OUT_DIR = EXP / "results/dm4c"

SOURCE_TYPES = {"RequirementFact", "ProhibitionFact", "DefinitionFact", "AuthorizationFact"}

CLASS_RULES = [  # first match wins
    ("I4 Safety", ["してはならない", "禁止", "bypass", "迂回", "fail-safe", "Fail-Safe", "fail-closed", "単一障害点"]),
    ("I3 Authority", ["権限", "認可", "承認主体", "職務分離", "authority", "委譲", "境界"]),
    ("I5 Provenance", ["台帳", "来歴", "スナップショット", "永続化", "ダイジェスト", "digest",
                       "不変", "immutable", "Commit Protocol", "監査", "audit", "証跡"]),
    ("I8 Validation", ["検証", "validation", "gate", "裏付け", "再評価", "確認"]),
    ("I7 Determinism", ["決定性", "決定論", "deterministic", "冱等", "idempotent", "単調", "Linearization", "Writer"]),
    ("I6 Identity", ["識別", "identity", "identifier", "一意"]),
    ("I2 Consistency", ["整合", "一貫", "矛盾", "同一性"]),
    ("I1 Structural", ["schema", "スキーマ", "形式", "構造", "束縛", "固化", "レイアウト"]),
]
TYPE_DEFAULT = {"ProhibitionFact": "I4 Safety", "AuthorizationFact": "I3 Authority",
                "DefinitionFact": "I1 Structural", "RequirementFact": "I2 Consistency"}

ENFORCE_RULES = [  # priority order
    ("runtime_enforced", ["してはならない", "禁止", "のみ", "境界で強制", "権限境界", "gate", "fail-closed", "単一障害点"]),
    ("human_review_required", ["承認", "認可", "裁定", "レビュー", "責任主体"]),
    ("compile_time_enforceable", ["schema", "スキーマ", "形式", "構造", "レイアウト", "一意", "deterministic", "冱等", "単調", "Linearization"]),
    ("audit_only", ["台帳", "ダイジェスト", "digest", "スナップショット", "永続化", "来歴", "監査", "audit", "証跡", "検証"]),
]

CONF_RANK = {"high": 0, "medium": 1, "low": 2}


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s).lower()


def classify(evidence: str, ftype: str) -> str:
    for cls, markers in CLASS_RULES:
        if any(m in evidence or m.lower() in evidence.lower() for m in markers):
            return cls
    return TYPE_DEFAULT[ftype]


def enforce(evidence: str) -> str:
    low = evidence.lower()
    for rule, markers in ENFORCE_RULES:
        if any(m in evidence or m.lower() in low for m in markers):
            return rule
    return "audit_only"


def main() -> int:
    inv = json.loads(INVENTORY.read_text())
    facts = inv["facts"]
    fact_by_id = {f["fact_id"]: f for f in facts}

    # inputs referenced (actor status context only — never read for derivation)
    dm4b = json.loads(DM4B_ADJ.read_text())

    groups = {}
    excluded = []
    for f in facts:
        if f["fact_type"] not in SOURCE_TYPES:
            excluded.append({"fact_id": f["fact_id"], "fact_type": f["fact_type"],
                             "reason": "not_invariant_source_type"})
            continue
        key = norm(f["evidence_phrase"])
        g = groups.setdefault(key, {"facts": [], "steps": set(), "subjects": Counter(),
                                    "type": f["fact_type"]})
        g["facts"].append(f["fact_id"])
        g["steps"].add(f["source_step"])
        g["subjects"][f["subject"]] += 1

    invariants = []
    for i, key in enumerate(sorted(groups), start=1):
        g = groups[key]
        fact_ids = sorted(g["facts"])
        rep = fact_by_id[fact_ids[0]]
        subject = g["subjects"].most_common(1)[0][0]
        cls = classify(rep["evidence_phrase"], g["type"])
        enf = enforce(rep["evidence_phrase"])
        conf = max(CONF_RANK[fact_by_id[fid]["confidence"]] for fid in fact_ids)
        conf_name = {0: "high", 1: "medium", 2: "low"}[conf]
        invariants.append({
            "invariant_id": f"DM4C-{i:05d}",
            "assertion": rep["evidence_phrase"],
            "subject": subject,
            "source_steps": sorted(g["steps"]),
            "supporting_facts": fact_ids,
            "evidence_phrases": [rep["evidence_phrase"]],
            "fact_type": g["type"],
            "class": cls,
            "enforcement": enf,
            "confidence": conf_name,
        })

    # clusters by normalized subject
    clusters_map = {}
    for iv in invariants:
        clusters_map.setdefault(norm(iv["subject"]), []).append(iv)
    clusters = []
    for i, key in enumerate(sorted(clusters_map), start=1):
        ivs = clusters_map[key]
        clusters.append({
            "cluster_id": f"CL-{i:03d}",
            "subject": ivs[0]["subject"],
            "invariant_ids": [iv["invariant_id"] for iv in ivs],
            "invariant_count": len(ivs),
            "classes": dict(sorted(Counter(iv["class"] for iv in ivs).items())),
            "source_steps": sorted({s for iv in ivs for s in iv["source_steps"]}),
        })

    accounted = sum(len(iv["supporting_facts"]) for iv in invariants) + len(excluded)
    if accounted != len(facts):
        sys.exit(f"FATAL: termination violated: accounted {accounted} != {len(facts)} facts")

    enf_counts = Counter(iv["enforcement"] for iv in invariants)
    class_counts = Counter(iv["class"] for iv in invariants)
    out_inv = {
        "schema_version": "chron-llm/dm4c-invariant-inventory/1",
        "generated_at": "2026-11-23",
        "inputs": {
            "dm3_fact_inventory": "results/dm3/dm3_fact_inventory.json",
            "dm4_actor_resolution": "results/dm4/dm4_actor_resolution.json",
            "dm4_actor_adjudication": "results/dm4/dm4_actor_adjudication.json",
            "actor_usage": "none — invariant extraction is actor-independent; unresolved actors ignored",
            "dm4_confirmed_actor_assignments": dm4b["metrics"]["overall_actor_status"]["confirmed_total"],
        },
        "facts_total": len(facts),
        "invariant_source_facts": len(facts) - len(excluded),
        "excluded_facts": excluded,
        "invariants": invariants,
        "metrics": {
            "invariant_count": len(invariants),
            "cluster_count": len(clusters),
            "runtime_enforceable": enf_counts["runtime_enforced"],
            "compile_time_enforceable": enf_counts["compile_time_enforceable"],
            "audit_only": enf_counts["audit_only"],
            "human_review_required": enf_counts["human_review_required"],
            "class_distribution": dict(sorted(class_counts.items())),
            "confidence_distribution": dict(sorted(Counter(iv["confidence"] for iv in invariants).items())),
            "termination": "all DM3 facts processed (invariant sources + excluded accounted)",
        },
        "forbidden_constraints_honored": {
            "causal_inference": False, "actor_inference": False,
            "dependency_inference": False, "llm_completion": False,
        },
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "invariant_inventory.json").write_text(json.dumps(out_inv, ensure_ascii=False, indent=2) + "\n")
    (OUT_DIR / "invariant_clusters.json").write_text(
        json.dumps({"schema_version": "chron-llm/dm4c-invariant-clusters/1",
                    "cluster_count": len(clusters), "clusters": clusters},
                   ensure_ascii=False, indent=2) + "\n")

    kernel_ready = [iv for iv in invariants if iv["enforcement"] in ("runtime_enforced", "compile_time_enforceable")]
    m = out_inv["metrics"]
    report = f"""# DM4c Invariant System Extraction Report

Date: 2026-11-23 | Deterministic lexical extraction; no LLM inference.

## Inputs
- results/dm3/dm3_fact_inventory.json ({len(facts)} facts, {len(inv['holds'])} holds)
- results/dm4/dm4_actor_resolution.json, results/dm4/dm4_actor_adjudication.json (context only)

FOCUS honored: actor-independent extraction; unresolved actors ignored;
actor fields were never read during derivation.

## Method
- Source types: Requirement / Prohibition / Definition / Authorization ({len(facts)-len(excluded)} facts).
  DependencyFact ({len(excluded)} facts) excluded — dependency inference forbidden.
- Dedup: normalized identical assertions merged; source_steps and supporting_facts aggregated.
- CLASSIFY: lexical marker table, first-match-wins; fact_type default fallback.
- ENFORCE: lexical priority runtime > human_review > compile_time > audit; default audit_only.
- Confidence: most conservative among supporting facts.

## Metrics
| metric | value |
|---|---|
| invariant_count | {m['invariant_count']} |
| cluster_count | {m['cluster_count']} |
| runtime_enforceable | {m['runtime_enforceable']} |
| compile_time_enforceable | {m['compile_time_enforceable']} |
| audit_only | {m['audit_only']} |
| human_review_required | {m['human_review_required']} |

Class distribution: {json.dumps(m['class_distribution'], ensure_ascii=False)}

Confidence distribution: {json.dumps(m['confidence_distribution'], ensure_ascii=False)}

Termination: {m['termination']} — {accounted}/{len(facts)} facts accounted, verified in-script.

## Kernel-ready invariants
{len(kernel_ready)} invariants enforceable by deterministic kernel checks
(runtime_enforced + compile_time_enforceable). See invariant_inventory.json
(enforcement field) for IDs.

## LISP IR readiness
Invariants are single-assertion predicates over canonical records/operations
(commit discipline, authority boundaries, digest binding, determinism,
prohibition gates) with source_steps + supporting_facts + evidence — directly
codifiable as SBCL predicate forms in the R1 kernel invariant set. audit_only
({m['audit_only']}) invariants are post-hoc provenance checks, not kernel
gates; human_review_required ({m['human_review_required']}) invariants must stay
outside kernel enforcement as review obligations.

## Limits
- Classification/enforcement are lexical markers over the evidence text; the
  class label reflects the dominant explicit vocabulary, not semantic judgment.
- No causal/dependency edges are asserted; cross-step identity is assertion-text
  equality, not paraphrase matching.
"""
    (OUT_DIR / "invariant_report.md").write_text(report)
    print(json.dumps(m, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
