#!/usr/bin/env python3
"""DM4 actor resolution for DM3 actor_absent holds — explicit evidence only.

Allowed evidence (per task): sentence itself, parent heading, unit title,
role tables within the same slice. Forbidden: cross-document guessing,
implicit invention, LLM completion. No actor is assigned unless a role term
appears verbatim in the sentence or in a heading strictly above it inside
the same DM2 record slice.

Resolution tiers:
  sentence      -> confidence high   (verbatim role token in evidence_phrase)
  parent_heading -> confidence medium (verbatim role token in nearest heading
                  above the sentence line, same slice)
  otherwise      -> unresolved (reason recorded, never guessed)

Multiple distinct role classes in one evidence unit -> unresolved
(multi-actor ambiguity; single actor required).

Run from experiment root:  python3 tools/dm4_resolve.py
"""
import json
import re
import sys
from pathlib import Path

EXP = Path(".")
INVENTORY = EXP / "results/dm3/dm3_fact_inventory.json"
DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
OUT = EXP / "results/dm4/dm4_actor_resolution.json"

# Verbatim lexical term -> resolution class. Mapping is literal vocabulary,
# not inference: the class name IS the term found.
EN_ROLES = {
    "Kernel": "Kernel", "Validator": "Validator", "Executor": "Executor",
    "Worker": "Worker", "Scheduler": "Scheduler", "Authority": "Authority",
    "Reviewer": "Reviewer", "Approver": "Approver", "Operator": "Operator",
    "User": "User", "ExternalSystem": "ExternalSystem", "System": "System",
}
JP_ROLES = {  # longest-first; terms already consumed by DM3 (システム, 検証者,
             # ワーカー, 実行主体, 裁定者, 裁断者, 管理者, 主体) cannot appear in
             # actor_absent holds by construction, so only new terms are listed
    "外部システム": "ExternalSystem",
    "承認主体": "Approver", "承認者": "Approver",
    "審査者": "Reviewer", "スケジューラ": "Scheduler",
}
HEAD_TERMS = list(EN_ROLES) + sorted(JP_ROLES, key=len, reverse=True)


def token_present(term: str, s: str) -> bool:
    """Script-aware boundary: Latin term must not be embedded in a longer Latin
    word; Japanese-adjacent occurrences are valid matches (Unicode \b counts
    kana/kanji as word chars and would miss e.g. 'Validatorは、')."""
    return re.search(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", s) is not None


def classes_in_sentence(s: str) -> set:
    found = set()
    for term, cls in EN_ROLES.items():
        if token_present(term, s):
            found.add(cls)
    for term, cls in JP_ROLES.items():
        if term in s:
            found.add(cls)
    return found


def heading_classes(line: str) -> set:
    found = set()
    for term in HEAD_TERMS:
        cls = EN_ROLES.get(term) or JP_ROLES.get(term)
        if cls and (token_present(term, line) if term in EN_ROLES else term in line):
            found.add(cls)
    return found


def main() -> int:
    inv = json.loads(INVENTORY.read_text())
    holds = [h for h in inv["holds"] if h["reason"] == "actor_absent"]

    step_rec = {}
    step_headings = {}
    for d in DM2_DIRS:
        for f in sorted((EXP / d).glob("STEP-*.dm2.json")):
            step = f.name.replace(".dm2.json", "")
            rec = json.loads(f.read_text())
            step_rec[step] = rec
            heads = []
            for i, raw in enumerate(rec["source_text"].split("\n")):
                ls = raw.strip()
                if ls.startswith("#"):
                    cls = heading_classes(ls)
                    if len(cls) == 1:
                        heads.append((i, ls, next(iter(cls))))
            step_headings[step] = heads

    resolutions = []
    unresolved = []
    conf = {}
    class_counts = {}

    for h in holds:
        step = h["source_step"]
        rec = step_rec[step]
        sent_idx = h["source_lines"][0] - rec["line_start"]

        sentence_classes = classes_in_sentence(h["evidence_phrase"])
        if len(sentence_classes) == 1:
            cls = next(iter(sentence_classes))
            resolutions.append({"hold_id": h["hold_id"], "source_step": step,
                                "source_lines": h["source_lines"],
                                "actor_class": cls, "evidence_source": "sentence",
                                "evidence_phrase": h["evidence_phrase"],
                                "confidence": "high"})
            conf["high"] = conf.get("high", 0) + 1
            class_counts[cls] = class_counts.get(cls, 0) + 1
            continue
        if len(sentence_classes) > 1:
            unresolved.append({"hold_id": h["hold_id"], "source_step": step,
                               "source_lines": h["source_lines"],
                               "reason": "multiple_role_tokens",
                               "candidate_classes": sorted(sentence_classes)})
            continue

        above = [(i, t, c) for i, t, c in step_headings[step] if i < sent_idx]
        if above:
            i, title, cls = above[-1]
            abs_line = rec["line_start"] + i
            resolutions.append({"hold_id": h["hold_id"], "source_step": step,
                                "source_lines": h["source_lines"],
                                "actor_class": cls, "evidence_source": "parent_heading",
                                "evidence_phrase": title,
                                "heading_line": abs_line,
                                "confidence": "medium"})
            conf["medium"] = conf.get("medium", 0) + 1
            class_counts[cls] = class_counts.get(cls, 0) + 1
            continue

        unresolved.append({"hold_id": h["hold_id"], "source_step": step,
                           "source_lines": h["source_lines"],
                           "reason": "no_explicit_actor_evidence"})

    if len(resolutions) + len(unresolved) != len(holds):
        sys.exit(f"FATAL: termination violated: processed {len(resolutions)+len(unresolved)} != {len(holds)}")

    reasons = {}
    for u in unresolved:
        reasons[u["reason"]] = reasons.get(u["reason"], 0) + 1

    out = {
        "schema_version": "chron-llm/dm4-actor-resolution/1",
        "generated_at": "2026-11-23",
        "input_inventory": "results/dm3/dm3_fact_inventory.json",
        "actor_absent_holds_total": len(holds),
        "resolutions": resolutions,
        "unresolved": unresolved,
        "metrics": {
            "resolved_count": len(resolutions),
            "unresolved_count": len(unresolved),
            "confidence_distribution": dict(sorted(conf.items())),
            "actor_class_distribution": dict(sorted(class_counts.items())),
            "unresolved_reason_counts": dict(sorted(reasons.items())),
            "evidence_source_counts": {
                "sentence": sum(1 for r in resolutions if r["evidence_source"] == "sentence"),
                "parent_heading": sum(1 for r in resolutions if r["evidence_source"] == "parent_heading"),
            },
            "termination": "all actor_absent holds processed",
        },
        "forbidden_constraints_honored": {
            "cross_document_guessing": False,
            "implicit_invention": False,
            "llm_completion": False,
            "resolution_within_slice_only": True,
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(out["metrics"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
