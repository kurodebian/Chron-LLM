#!/usr/bin/env python3
"""DM4b adjudication of medium-confidence (parent-heading) actor assignments.

An assignment becomes CONFIRMED only when literal evidence binds the sentence's
entity to the assigned actor class INSIDE THE SAME DM2 slice (same document):
  - authority_table_linkage: a table row in the slice contains the entity
    token AND exactly the assigned role token
  - role_ownership_statement: a non-heading line in the slice contains entity
    token AND assigned role token AND an ownership marker (のみ/担当/責任/所有者/owner)
CONFLICT (entity bound to a different/ambiguous class by the same evidence
forms) -> REJECTED. No literal linkage found -> UNRESOLVED.

Role vocabulary is literal actor names (EN case-insensitive; JP full DM3 actor
lexicon). Generic concept words like 権限 are NOT actor names and are excluded.
Entity tokens: quoted 「…」 contents, identifier-shaped Latin tokens
(NAE-OPEN-12, INV-167-20), and capitalised Latin phrases (Canonical History).
No actors are invented; DM2 is read-only.

Run from experiment root:  python3 tools/dm4b_adjudicate.py
"""
import json
import re
import sys
from pathlib import Path

EXP = Path(".")
RESOLUTION = EXP / "results/dm4/dm4_actor_resolution.json"
DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
OUT = EXP / "results/dm4/dm4_actor_adjudication.json"

EN_ROLES = {
    "Kernel": "Kernel", "Validator": "Validator", "Executor": "Executor",
    "Worker": "Worker", "Scheduler": "Scheduler", "Authority": "Authority",
    "Reviewer": "Reviewer", "Approver": "Approver", "Operator": "Operator",
    "User": "User", "ExternalSystem": "ExternalSystem", "System": "System",
}
JP_ROLES = {  # actor NAMES only (DM3 actor lexicon + DM4 additions)
    "外部システム": "ExternalSystem", "システム": "System",
    "承認主体": "Approver", "承認者": "Approver",
    "審査者": "Reviewer", "スケジューラ": "Scheduler",
    "検証者": "Validator", "ワーカー": "Worker", "実行主体": "Executor",
    "裁定者": "Authority", "裁断者": "Authority", "管理者": "Operator",
}
JP_ROLES_ORDER = sorted(JP_ROLES, key=len, reverse=True)
OWNERSHIP_MARKERS = ["のみ", "担当", "責任", "所有者", "owner", "Owner"]

QUOTED_RE = re.compile(r"「[^」]+」")
IDENT_RE = re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]+(?:[A-Za-z0-9]*[-.][A-Za-z0-9_]+)+(?![A-Za-z0-9_])|(?<![A-Za-z0-9_])[A-Za-z][A-Za-z0-9]*[0-9][A-Za-z0-9]*(?![A-Za-z0-9_])")
CAP_RE = re.compile(r"(?<![A-Za-z0-9_])[A-Z][A-Za-z]{2,}(?:[ \t]+[A-Z][A-Za-z]{2,})+(?![A-Za-z0-9_])")


def token_present(term: str, s: str) -> bool:
    if term in JP_ROLES:
        return term in s
    return re.search(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", s, re.IGNORECASE) is not None


def role_classes(line: str) -> set:
    found = set()
    for term, cls in EN_ROLES.items():
        if token_present(term, line):
            found.add(cls)
    for term in JP_ROLES_ORDER:  # longest-first: 外部システム beats システム
        if term in line:
            found.add(JP_ROLES[term])
    return found


def entities(sentence: str) -> set:
    ents = {q[1:-1] for q in QUOTED_RE.findall(sentence)}
    ents.update(IDENT_RE.findall(sentence))
    ents.update(CAP_RE.findall(sentence))
    return {e for e in ents if e not in EN_ROLES}


def main() -> int:
    out_data = json.loads(RESOLUTION.read_text())
    mediums = [r for r in out_data["resolutions"] if r["confidence"] == "medium"]

    step_text = {}
    for d in DM2_DIRS:
        for f in sorted((EXP / d).glob("STEP-*.dm2.json")):
            step = f.name.replace(".dm2.json", "")
            step_text[step] = json.loads(f.read_text())["source_text"].split("\n")

    confirmed, rejected, unresolved = [], [], []

    for r in mediums:
        step = r["source_step"]
        assigned = r["actor_class"]
        lines = step_text[step]
        ents = entities(r["evidence_phrase"])
        if not ents:
            unresolved.append({"hold_id": r["hold_id"], "source_step": step,
                               "source_lines": r["source_lines"], "actor_class": assigned,
                               "reason": "no_entity_token_for_linkage"})
            continue

        # same-document (slice) evidence: authority tables + role ownership
        # statements. No cross-document reasoning.
        table_link = []   # (classes, evidence_line)
        owner_link = []
        for line in lines:
            ls = line.strip()
            if not ls or ls.startswith("#"):
                continue
            if not any(e in ls for e in ents):
                continue
            classes = role_classes(ls)
            if not classes:
                continue
            if ls.count("|") >= 3:
                table_link.append((classes, ls))
            elif any(m in ls for m in OWNERSHIP_MARKERS):
                owner_link.append((classes, ls))

        conflict = any(e[0] != {assigned} for e in table_link + owner_link)
        match = any(e[0] == {assigned} for e in table_link) or any(
            e[0] == {assigned} for e in owner_link)

        if conflict:
            rejected.append({"hold_id": r["hold_id"], "source_step": step,
                             "source_lines": r["source_lines"], "actor_class": assigned,
                             "reason": "entity_bound_to_different_class",
                             "conflict_evidence": sorted({c for cs, _ in table_link + owner_link for c in cs})})
            continue
        if match:
            rule = "authority_table_linkage" if any(e[0] == {assigned} for e in table_link) else "role_ownership_statement"
            ev = next(l for cs, l in (table_link if rule == "authority_table_linkage" else owner_link) if cs == {assigned})
            confirmed.append({"hold_id": r["hold_id"], "source_step": step,
                              "source_lines": r["source_lines"], "actor_class": assigned,
                              "adjudication": "CONFIRMED", "rule": rule,
                              "evidence_line": ev, "confidence": "high"})
            continue
        unresolved.append({"hold_id": r["hold_id"], "source_step": step,
                           "source_lines": r["source_lines"], "actor_class": assigned,
                           "reason": "no_literal_linkage_in_slice"})

    if len(confirmed) + len(rejected) + len(unresolved) != len(mediums):
        sys.exit(f"FATAL: termination violated: {len(confirmed)+len(rejected)+len(unresolved)} != {len(mediums)}")

    per_actor = {}
    for c in confirmed:
        per_actor[c["actor_class"]] = per_actor.get(c["actor_class"], 0) + 1
    per_actor_unres = {}
    for u in unresolved:
        per_actor_unres[u["actor_class"]] = per_actor_unres.get(u["actor_class"], 0) + 1

    # Overall actor status across the whole actor_absent population:
    # DM4 sentence-level (high) assignments are CONFIRMED by the same rule
    # (explicit textual binding in the sentence itself); medium adjudicated here.
    highs = [r for r in out_data["resolutions"] if r["confidence"] == "high"]
    per_actor_conf = dict(per_actor)
    for h in highs:
        per_actor_conf[h["actor_class"]] = per_actor_conf.get(h["actor_class"], 0) + 1
    per_actor_rej = {}
    for x in rejected:
        per_actor_rej[x["actor_class"]] = per_actor_rej.get(x["actor_class"], 0) + 1
    overall_unresolved = (len(unresolved) + len(out_data["unresolved"]))
    overall = {
        "confirmed_total": len(highs) + len(confirmed),
        "rejected_total": len(rejected),
        "unresolved_total": overall_unresolved,
        "per_actor_confirmed": dict(sorted(per_actor_conf.items())),
        "per_actor_rejected": dict(sorted(per_actor_rej.items())),
        "sources": {
            "sentence_explicit_high": len(highs),
            "adjudicated_medium_confirmed": len(confirmed),
            "adjudicated_medium_rejected": len(rejected),
            "adjudicated_medium_unresolved": len(unresolved),
            "dm4_unresolved_holds": len(out_data["unresolved"]),
        },
    }

    out = {
        "schema_version": "chron-llm/dm4b-actor-adjudication/1",
        "generated_at": "2026-11-23",
        "input": "results/dm4/dm4_actor_resolution.json",
        "medium_assignments_reviewed": len(mediums),
        "confirmed": confirmed,
        "rejected": rejected,
        "unresolved": unresolved,
        "metrics": {
            "confirmed_count": len(confirmed),
            "rejected_count": len(rejected),
            "unresolved_count": len(unresolved),
            "overall_actor_status": overall,
            "per_actor_breakdown": {
                "confirmed": dict(sorted(per_actor.items())),
                "unresolved_medium": dict(sorted(per_actor_unres.items())),
            },
            "rule_counts": {
                "authority_table_linkage": sum(1 for c in confirmed if c["rule"] == "authority_table_linkage"),
                "role_ownership_statement": sum(1 for c in confirmed if c["rule"] == "role_ownership_statement"),
            },
            "unresolved_reason_counts": {
                "no_entity_token_for_linkage": sum(1 for u in unresolved if u["reason"] == "no_entity_token_for_linkage"),
                "no_literal_linkage_in_slice": sum(1 for u in unresolved if u["reason"] == "no_literal_linkage_in_slice"),
            },
            "termination": "all medium-confidence assignments adjudicated",
        },
        "forbidden_constraints_honored": {
            "invent_actors": False, "infer_new_actors": False,
            "cross_document_reasoning": False, "llm_completion": False,
        },
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(out["metrics"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
