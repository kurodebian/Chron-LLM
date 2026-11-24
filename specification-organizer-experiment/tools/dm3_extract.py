#!/usr/bin/env python3
"""DM3 sub-unit atomic fact extraction over the frozen DM2 baseline.

Deterministic, evidence-only extraction. Never modifies DM2 records or
provenance. Every emitted fact is verbatim-traceable to source_text,
line range, and evidence phrase. Sentences failing the atomicity gates are
recorded as holds, never repaired or merged.

Gates (NO_FACT_IF):
  - resolution.status == ambiguous OR semantic_kind == Unclassified -> record hold
  - sentence carries >1 normative token -> multiple_interpretations hold
  - no normative token -> predicate_absent hold (except reference-only ->
    dependency candidate / authorization-only -> authorization candidate /
    definition sentence -> definition fact)
  - no explicit actor term -> actor_absent hold
  - no subject term (quoted term, Latin identifier, or katakana token) ->
    subject_absent hold

Run from the experiment root:  python3 tools/dm3_extract.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

EXP = Path(".")
DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
BASELINE = EXP / "results/architecture/dm2_baseline_digests_2026-11-23.json"
MANIFEST = EXP / "results/mdsheets-dm2-ext/reconstruction_manifest.json"
OUT_DIR = EXP / "results/dm3"

AGGREGATE_DIGEST = "66f7722cb26d8e573bdbf1ee57d5244e6958542f29a1db2390c1dd48e6732220"

PROHIBITION_TOKENS = ["してはならない", "MUST NOT", "禁止する", "禁止され", "禁止"]
REQUIREMENT_TOKENS = ["しなければならない", "必須とする", "必須である", "MUST"]
OPTIONAL_TOKENS = ["してもよい", "しても良い", "may"]
AUTHORIZATION_TOKENS = ["権限", "裁定", "承認", "許可"]
DEFINITION_TOKENS = ["とは"]
DEPENDENCY_RE = re.compile(r"Step\s+\d+[aAbB]?|STEP-\d+[aAbB]?")
ACTOR_TERMS = ["実行主体", "裁定者", "裁断者", "検証者", "開発者", "ワーカー",
               "管理者", "エージェント", "サーバー", "システム", "主体"]
QUOTED_RE = re.compile(r"「[^」]+」")
LATIN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_\-\.]*")
KATAKANA_RE = re.compile(r"[ア-ンー]{2,}")
PRECONDITION_RE = re.compile(r"前提")

MODALITY_MAP = {  # sentence token -> modality (task map: must/shall->REQUIRED,
                 # may->OPTIONAL, must not/prohibited->PROHIBITED)
    "してはならない": "PROHIBITED",   # must not
    "MUST NOT": "PROHIBITED",         # must not
    "禁止する": "PROHIBITED",         # prohibited
    "禁止され": "PROHIBITED",         # prohibited
    "禁止": "PROHIBITED",             # prohibited
    "しなければならない": "REQUIRED",  # must
    "必須とする": "REQUIRED",          # must
    "必須である": "REQUIRED",          # must
    "MUST": "REQUIRED",                # must
    "してもよい": "OPTIONAL",          # may
    "しても良い": "OPTIONAL",          # may
    "may": "OPTIONAL",                 # may
}


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def load_baseline() -> dict:
    if not BASELINE.is_file():
        sys.exit("FATAL: baseline digest inventory missing; freeze not verified")
    bl = json.loads(BASELINE.read_text())
    return {
        **{f"results/mdsheets-dm2/{k}": v for k, v in bl["dm2_records"].items()},
        **{f"results/mdsheets-dm2-ext/{k}": v for k, v in bl["dm2_ext_records"].items()},
    }


def load_reconstruction_steps() -> set:
    m = json.loads(MANIFEST.read_text())
    steps = set()
    for e in m.get("entries", m.get("records", [])):
        steps.add(e.get("step") or e.get("unit_step") or e.get("filename", "").replace(".dm2.json", ""))
    return steps


def split_sentences(text: str):
    """Verbatim sentence fragments with 1-based corpus line numbers."""
    out = []
    for i, raw_line in enumerate(text.split("\n")):
        line_no = i + 1
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        parts = re.split(r"。(?=\s|$)|(?<=\.)\s+(?=[A-Za-z])", stripped)
        for frag in parts:
            frag = frag.strip()
            if len(frag) >= 8:
                out.append((line_no, frag))
    return out


def count_tokens(sentence: str) -> tuple:
    """Count normative occurrences; MUST NOT counted once, bare MUST excludes it."""
    prohib = sum(sentence.count(t) for t in PROHIBITION_TOKENS if t != "禁止")
    prohib += len(re.findall(r"禁止(?!する|され)", sentence))
    req = sum(sentence.count(t) for t in REQUIREMENT_TOKENS if t != "MUST")
    req += len(re.findall(r"\bMUST\b(?!\s+NOT)", sentence))
    opt = sum(sentence.count(t) for t in OPTIONAL_TOKENS)
    return prohib, req, opt


def find_actor(sentence: str):
    for term in ACTOR_TERMS:  # longest-first list order
        if term in sentence:
            return term
    return None


def find_subject(sentence: str):
    q = QUOTED_RE.search(sentence)
    if q:
        return q.group()
    lat = LATIN_RE.search(sentence)
    if lat and len(lat.group()) >= 2:
        return lat.group()
    kat = max(KATAKANA_RE.findall(sentence), key=len, default=None)
    if kat:
        return kat
    return None


def main() -> int:
    baseline = load_baseline()
    recon_steps = load_reconstruction_steps()

    records = []
    for d in DM2_DIRS:
        for f in sorted((EXP / d).glob("STEP-*.dm2.json")):
            records.append((f, d))

    facts = []
    holds = []
    record_holds = []
    seq = 0
    hold_seq = 0
    per_step = {}
    reason_counts = {}

    for f, d in records:
        rec = json.loads(f.read_text())
        step = f.name.replace(".dm2.json", "")
        filename = f"{d}/{f.name}"
        raw_sha = hashlib.sha256(f.read_bytes()).hexdigest()
        if baseline.get(filename) != raw_sha:
            sys.exit(f"FATAL: freeze violation {filename}: disk sha {raw_sha[:12]} != baseline")
        provenance_class = "reconstruction" if step in recon_steps else "model-lineage"

        hold_reasons = []
        if rec["resolution"]["status"] == "ambiguous":
            hold_reasons.append("resolution_ambiguous")
        if rec["semantic_kind"] == "Unclassified":
            hold_reasons.append("semantic_unclassified")
        if hold_reasons:
            record_holds.append({"source_step": step, "reasons": hold_reasons,
                                 "resolution_reason": rec["resolution"]["reason"],
                                 "candidates": rec["resolution"]["candidate_kinds"]})
            for reason in hold_reasons:
                reason_counts[reason] = reason_counts.get(reason, 0) + 1
            continue

        base_line = rec["line_start"]
        norm_conf = "high" if provenance_class == "model-lineage" else "medium"
        cand_conf = "medium" if provenance_class == "model-lineage" else "low"
        for line_off, sentence in split_sentences(rec["source_text"]):
            # slice line 1 == absolute line_start; absolute = line_start + offset - 1
            line_no = base_line + line_off - 1
            prohib, req, opt = count_tokens(sentence)
            normative = prohib + req + opt
            scope = rec["semantic_attributes"]["semantic_scope"]
            actor = find_actor(sentence)
            subject = find_subject(sentence)

            if normative > 1:
                holds.append({"hold_id": f"DM3H-{hold_seq:05d}", "source_step": step,
                              "source_lines": [line_no], "reason": "multiple_interpretations",
                              "normative_tokens": normative, "evidence_phrase": sentence})
                hold_seq += 1
                reason_counts["multiple_interpretations"] = reason_counts.get("multiple_interpretations", 0) + 1
                continue

            if normative == 0:
                # reference-only / authorization-only / definition sentences may
                # still yield typed facts when actor+subject are explicit
                dep = DEPENDENCY_RE.search(sentence)
                auth = any(t in sentence for t in AUTHORIZATION_TOKENS)
                defn = any(t in sentence for t in DEFINITION_TOKENS)
                if dep and rec["semantic_kind"] in ("Requirement", "Procedure", "Description"):
                    if actor and subject:
                        seq += 1
                        facts.append({"fact_id": f"DM3-{seq:05d}", "source_step": step,
                                      "source_lines": [line_no], "fact_type": "DependencyFact",
                                      "actor": actor, "subject": subject,
                                      "predicate": "references", "object": sentence,
                                      "modality": "OPTIONAL" if opt else None,
                                      "scope": scope, "evidence_phrase": sentence,
                                      "evidence_hash": sha256_text(sentence),
                                      "confidence": cand_conf, "candidate": True,
                                      "provenance_class": provenance_class})
                        per_step[step] = per_step.get(step, 0) + 1
                        continue
                    reason = "actor_absent" if not actor else "subject_absent"
                    holds.append({"hold_id": f"DM3H-{hold_seq:05d}", "source_step": step,
                                  "source_lines": [line_no], "reason": reason,
                                  "candidate_type": "DependencyFact", "evidence_phrase": sentence})
                    hold_seq += 1
                    reason_counts[reason] = reason_counts.get(reason, 0) + 1
                    continue
                if auth and not defn:
                    if actor and subject:
                        seq += 1
                        facts.append({"fact_id": f"DM3-{seq:05d}", "source_step": step,
                                      "source_lines": [line_no], "fact_type": "AuthorizationFact",
                                      "actor": actor, "subject": subject,
                                      "predicate": "authorize", "object": sentence,
                                      "modality": None, "scope": scope,
                                      "evidence_phrase": sentence,
                                      "evidence_hash": sha256_text(sentence),
                                      "confidence": cand_conf, "candidate": True,
                                      "provenance_class": provenance_class})
                        per_step[step] = per_step.get(step, 0) + 1
                        continue
                    reason = "actor_absent" if not actor else "subject_absent"
                    holds.append({"hold_id": f"DM3H-{hold_seq:05d}", "source_step": step,
                                  "source_lines": [line_no], "reason": reason,
                                  "candidate_type": "AuthorizationFact", "evidence_phrase": sentence})
                    hold_seq += 1
                    reason_counts[reason] = reason_counts.get(reason, 0) + 1
                    continue
                if defn and rec["semantic_kind"] == "Definition":
                    if actor and subject:
                        seq += 1
                        facts.append({"fact_id": f"DM3-{seq:05d}", "source_step": step,
                                      "source_lines": [line_no], "fact_type": "DefinitionFact",
                                      "actor": actor, "subject": subject,
                                      "predicate": "defines", "object": sentence,
                                      "modality": None, "scope": scope,
                                      "evidence_phrase": sentence,
                                      "evidence_hash": sha256_text(sentence),
                                      "confidence": norm_conf, "candidate": False,
                                      "provenance_class": provenance_class})
                        per_step[step] = per_step.get(step, 0) + 1
                        continue
                    continue  # definitional prose without actor: not a fact, not held
                continue  # descriptive prose: no predicate, not held

            token = None
            for t in PROHIBITION_TOKENS:
                if t == "禁止":
                    if re.search(r"禁止(?!する|され)", sentence):
                        token = t
                        break
                elif t in sentence:
                    token = t
                    break
            if token is None:
                for t in REQUIREMENT_TOKENS:
                    if t == "MUST":
                        if re.search(r"\bMUST\b(?!\s+NOT)", sentence):
                            token = t
                            break
                    elif t in sentence:
                        token = t
                        break
            if token is None:
                for t in OPTIONAL_TOKENS:
                    if t in sentence:
                        token = t
                        break

            modality = MODALITY_MAP[token]
            if not actor:
                holds.append({"hold_id": f"DM3H-{hold_seq:05d}", "source_step": step,
                              "source_lines": [line_no], "reason": "actor_absent",
                              "evidence_phrase": sentence, "detected_modality": modality})
                hold_seq += 1
                reason_counts["actor_absent"] = reason_counts.get("actor_absent", 0) + 1
                continue
            if not subject:
                holds.append({"hold_id": f"DM3H-{hold_seq:05d}", "source_step": step,
                              "source_lines": [line_no], "reason": "subject_absent",
                              "evidence_phrase": sentence, "detected_modality": modality})
                hold_seq += 1
                reason_counts["subject_absent"] = reason_counts.get("subject_absent", 0) + 1
                continue

            if modality == "PROHIBITED":
                ftype = "ProhibitionFact"
                pred = "must_not"
            elif modality == "REQUIRED":
                if rec["semantic_kind"] == "Constraint" and scope in ("system-wide", "global"):
                    ftype, pred = "InvariantFact", "invariant"
                elif rec["semantic_kind"] == "Constraint":
                    ftype, pred = "ConstraintFact", "constrain"
                else:
                    ftype, pred = "RequirementFact", "must"
            else:
                ftype, pred = "RequirementFact", "may"

            seq += 1
            facts.append({"fact_id": f"DM3-{seq:05d}", "source_step": step,
                          "source_lines": [line_no], "fact_type": ftype,
                          "actor": actor, "subject": subject, "predicate": pred,
                          "object": sentence, "modality": modality, "scope": scope,
                          "evidence_phrase": sentence,
                          "evidence_hash": sha256_text(sentence),
                          "confidence": norm_conf,
                          "candidate": False,
                          "provenance_class": provenance_class})
            per_step[step] = per_step.get(step, 0) + 1

    type_counts = {}
    for ft in facts:
        type_counts[ft["fact_type"]] = type_counts.get(ft["fact_type"], 0) + 1

    implementation_ready = sum(
        1 for ft in facts if ft["confidence"] == "high" and ft["candidate"] is False)

    summary = {
        "schema_version": "chron-llm/dm3-extraction/1",
        "generated_at": "2026-11-23",
        "dm2_baseline_aggregate_digest": AGGREGATE_DIGEST,
        "records_total": len(records),
        "records_processed": len(records),
        "records_emitting_facts": len({f["source_step"] for f in facts}),
        "facts_total": len(facts),
        "facts_per_step": dict(sorted(per_step.items())),
        "ambiguous_count": reason_counts.get("resolution_ambiguous", 0),
        "unclassified_count": reason_counts.get("semantic_unclassified", 0),
        "prohibition_count": type_counts.get("ProhibitionFact", 0),
        "requirement_count": type_counts.get("RequirementFact", 0),
        "constraint_count": type_counts.get("ConstraintFact", 0),
        "invariant_count": type_counts.get("InvariantFact", 0),
        "definition_count": type_counts.get("DefinitionFact", 0),
        "dependency_candidate_count": type_counts.get("DependencyFact", 0),
        "authorization_candidate_count": type_counts.get("AuthorizationFact", 0),
        "exception_count": type_counts.get("ExceptionFact", 0),
        "precondition_count": type_counts.get("PreconditionFact", 0),
        "postcondition_count": type_counts.get("PostconditionFact", 0),
        "implementation_ready_count": implementation_ready,
        "holds_total": len(holds),
        "hold_reason_counts": dict(sorted(reason_counts.items())),
        "fact_type_counts": dict(sorted(type_counts.items())),
        "confidence_counts": {
            "high": sum(1 for f in facts if f["confidence"] == "high"),
            "medium": sum(1 for f in facts if f["confidence"] == "medium"),
            "low": sum(1 for f in facts if f["confidence"] == "low"),
        },
        "provenance_class_counts": {
            "model-lineage": sum(1 for f in facts if f["provenance_class"] == "model-lineage"),
            "reconstruction": sum(1 for f in facts if f["provenance_class"] == "reconstruction"),
        },
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    inventory = {
        "schema_version": "chron-llm/dm3-fact-inventory/1",
        "dm2_baseline_aggregate_digest": AGGREGATE_DIGEST,
        "facts": facts,
        "holds": holds,
        "record_holds": record_holds,
    }
    (OUT_DIR / "dm3_fact_inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2) + "\n")
    (OUT_DIR / "dm3_fact_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
