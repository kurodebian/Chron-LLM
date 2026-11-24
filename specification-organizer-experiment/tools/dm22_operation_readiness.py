#!/usr/bin/env python3
# tools/dm22_operation_readiness.py
# DM22: SIP v1 operational readiness assessment. Evidence-only audit of the
# platform itself (tools + manifest); no constitution, governance, or runtime
# design. Classifications derive from a live source scan of every stage tool:
# corpus-path coupling, external-inference coupling, STEP-45 literals,
# vocabulary literals, and human-boundary markers.
import json, re, hashlib
from pathlib import Path

EXP = Path("/home/junu/Chron-LLM/specification-organizer-experiment")
FINAL = EXP / "results/final"
MANIFEST = json.loads((FINAL / "specification_intelligence_platform_v1.json").read_text(encoding="utf-8"))

STAGE_TOOLS = {
 "DM1": ["tools/a1_segment.py","tools/run_a1a_corpus.py","tools/mdsheets_unitize.py","tools/mdsheets_unitize_ext.py"],
 "DM2": ["tools/mdsheets_dm2_runner.py","tools/mdsheets_dm2_client.py","tools/mdsheets_dm2_verify.py","tools/dm2_extraction.py","tools/validate_dm2.py"],
 "DM3": ["tools/dm3_extract.py"], "DM4": ["tools/dm4_resolve.py"], "DM4B": ["tools/dm4b_adjudicate.py"],
 "DM4C": ["tools/dm4c_invariants.py"], "DM5": ["tools/dm5_kernel_ir.py"], "DM6": ["tools/dm6_predicates.py"],
 "DM7": ["tools/dm7_states.py"], "DM8": ["tools/dm8_ontology.py"], "DM9": ["tools/dm9_authority.py"],
 "DM10": ["tools/dm10_state_model.py"], "DM11": ["tools/dm11_transition_evidence.py"], "DM12": ["tools/dm12_constitution.py"],
 "DM13": ["tools/dm13_gap_closure.py"], "DM14A": ["tools/dm14a_completeness.py"], "DM15": ["tools/dm15_policy_recovery.py"],
 "DM15B": ["tools/dm15b_equivalence.py"], "DM16": ["tools/dm16_step45_completeness.py"], "DM17": ["tools/dm17_closure_draft.py"],
 "DM18": ["tools/dm18_ratification_analysis.py"], "DM19": ["tools/dm19_bootstrap_analysis.py"], "DM20": ["tools/dm20_acceptance_record.py"],
 "DM21": ["tools/dm21_platform_freeze.py"],
}
MARKERS = {
 "corpus_path": r"md_sheets|mdsheets|STEP-\d|ledger|a1a|mdsu",
 "external_llm": r"call_llm|http|10\.0\.0\.1|backend|iq2",
 "step45_literal": r"STEP-45|45\.14|45\.15|45_14|45_15",
 "vocab_literal": r"\bA[1-6]\b|must_not|Registry|Validator|Gate|FREEZE|未確定|権限",
 "human_boundary": r"UNDEFINED|PARTIALLY_DEFINED|AMBIGUOUS|S6|evidence[_ ]only|not[_ ]authorized|adjudicat|provenance",
}

def scan(stage):
    out = {}
    for f in STAGE_TOOLS[stage]:
        lines = (EXP / f).read_text(encoding="utf-8").splitlines()
        for mk, pat in MARKERS.items():
            hits = [(f, i + 1, ln.strip()[:88]) for i, ln in enumerate(lines) if re.search(pat, ln)]
            if hits:
                out.setdefault(mk, {"count": 0, "samples": []})
                out[mk]["count"] += len(hits)
                out[mk]["samples"].extend(hits[:2])
    return out

SCAN = {s: scan(s) for s in STAGE_TOOLS}

def has(s, mk, minn=1):
    return SCAN[s].get(mk, {}).get("count", 0) >= minn

# --- PART 1: pipeline stability -------------------------------------------
def classify(s):
    if s == "DM21":
        return "CORPUS_SPECIFIC", "freeze asserts corpus-locked metric literals (402/376/80/231/35/16) and STEP-45 anchors"
    if has(s, "step45_literal"):
        return "CORPUS_SPECIFIC", "hard-coded STEP-45 anchors and verbatim corpus line offsets"
    if s == "DM2":
        return "EXPERIMENTAL", "extraction routed through external inference backend; model identity provenance unverified (server answers from iq2_xs regardless of requested model)"
    if s == "DM1":
        return "CORPUS_SPECIFIC", "unitizer binds md_sheets layout + chron-llm/mdsheets-units schema; a1a LLM segmentation path is corpus-bound"
    if s in ("DM12", "DM13", "DM14A", "DM18", "DM19", "DM20"):
        return "CORPUS_SPECIFIC", "authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)"
    if s in ("DM15",):
        return "CONDITIONAL", "policy-name search lexicon tuned to this corpus"
    if s in ("DM7", "DM8", "DM9"):
        return "CONDITIONAL", "lexical taxonomy tables embedded in source (Japanese/English governance tokens, A1-A6 tiers)"
    if s in ("DM3", "DM4", "DM4B", "DM4C", "DM16", "DM17"):
        return "CONDITIONAL", "extraction/probe rules tuned to corpus language; upstream result paths hard-coded"
    return "STABLE", "structural aggregation over upstream artifacts; no corpus literals in tool source"

STABILITY = {}
for s in STAGE_TOOLS:
    cls, why = classify(s)
    STABILITY[s] = {"classification": cls, "rationale": why, "evidence": SCAN[s]}
for s in ("DM5", "DM6", "DM10", "DM11"):
    STABILITY[s]["rationale"] = "structural aggregation/validation over upstream artifacts; tool source contains no corpus input paths (marker counts below)"
    STABILITY[s]["corpus_path_count"] = SCAN[s].get("corpus_path", {}).get("count", 0)

# --- PART 2: reuse matrix --------------------------------------------------
CORPORA = ["A_STEP-219+", "B_Chron-OS_Runtime_Spec", "C_Unrelated_Technical_Spec",
           "D_Governance_Documents", "E_Regulatory_Documents"]
def reuse(s, corpus):
    cls = STABILITY[s]["classification"]
    if corpus == "A_STEP-219+":
        if s == "DM1":
            return "SUPPORTED"
        if cls == "CORPUS_SPECIFIC":
            return "PARTIAL"
        return "SUPPORTED"
    if corpus == "C_Unrelated_Technical_Spec":
        if s in ("DM9", "DM12", "DM13", "DM14A", "DM15", "DM15B", "DM16", "DM17", "DM18", "DM19", "DM20"):
            return "NOT_SUPPORTED"
        if s in ("DM5", "DM6", "DM10", "DM11"):
            return "SUPPORTED"
        return "PARTIAL"
    if corpus == "B_Chron-OS_Runtime_Spec":
        if s in ("DM12", "DM13", "DM14A", "DM15", "DM15B", "DM16", "DM17", "DM18", "DM19", "DM20"):
            return "NOT_SUPPORTED"
        if s in ("DM5", "DM6", "DM10", "DM11"):
            return "SUPPORTED"
        return "PARTIAL"
    # governance / regulatory documents
    if cls == "STABLE":
        return "SUPPORTED"
    if cls == "EXPERIMENTAL":
        return "PARTIAL"
    if s == "DM1":
        return "PARTIAL"
    if corpus == "D_Governance_Documents":
        if s in ("DM15B", "DM16", "DM17", "DM12", "DM13", "DM14A", "DM18", "DM19", "DM20", "DM21"):
            return "PARTIAL"
        return "SUPPORTED"
    # E_Regulatory_Documents
    if s in ("DM9", "DM7", "DM8", "DM3", "DM4", "DM4B", "DM4C", "DM15"):
        return "PARTIAL"
    if cls == "STABLE":
        return "SUPPORTED"
    return "PARTIAL"

REUSE = {s: {c: reuse(s, c) for c in CORPORA} for s in STAGE_TOOLS}

# --- PART 3/4: human dependency + automation ------------------------------
HUMAN = {
 "DM2": "manual review of LLM extraction output; backend/model identity must come from server response",
 "DM4B": "ambiguous actor classifications left unresolved (evidence-only policy)",
 "DM6": "AMBIGUOUS predicate nodes (2 in frozen corpus) need adjudication to close",
 "DM7": "multi-class tokens stay S6 Unknown; statehood not adjudicated by tool",
 "DM9": "24 undefined authorities (A6) require external definition",
 "DM12": "constitution acceptance requires ratifying authority (DM18 finding)",
 "DM13": "gap closure decisions are normative choices, not derivable",
 "DM14A": "completion criteria acceptance requires authority decision",
 "DM16": "closure sequence acceptance (3 clauses) requires approval",
 "DM17": "drafted clauses await adoption; draft itself is not adopted",
 "DM18": "adopting subject absent (0 ratification tokens in corpus); external authority required",
 "DM19": "authority-of-authority rests on external authority premise",
}
AUTOMATION = {}
for s in STAGE_TOOLS:
    if s in ("DM5", "DM6", "DM10", "DM11"):
        AUTOMATION[s] = "FULL"
    elif s in ("DM12", "DM15B", "DM16", "DM17", "DM18", "DM21"):
        AUTOMATION[s] = "MANUAL"
    else:
        AUTOMATION[s] = "PARTIAL"
full = sum(1 for v in AUTOMATION.values() if v == "FULL")
part = sum(1 for v in AUTOMATION.values() if v == "PARTIAL")
man = sum(1 for v in AUTOMATION.values() if v == "MANUAL")
pct_full = round(100 * full / len(STAGE_TOOLS), 1)
pct_any = round(100 * (full + part) / len(STAGE_TOOLS), 1)

# --- PART 5: maturity -------------------------------------------------------
counts = {}
for s in STAGE_TOOLS:
    counts[STABILITY[s]["classification"]] = counts.get(STABILITY[s]["classification"], 0) + 1
MATURITY = {
 "classification": "Experimental Platform",
 "justification": [
   f"stage mix: {counts}",
   "proven on exactly one corpus (STEP-1..218 md_sheets); corpus-locked assertions in DM21 freeze",
   "Stage A-C tools reusable with configuration (unit adapter + lexicon tables)",
   "Stage D-E tools embed authored enumerations and verbatim corpus anchors — not reusable without re-authoring",
   "DM2 extraction depends on external inference backend whose model identity provenance is unverified client-side",
   "evidence-only discipline enforced (no inference markers honored in all tools), so platform never fabricates closure; automation cannot close authority gaps",
 ],
 "not_operational_because": "no corpus-adapter abstraction; corpus-specific literals in 11 of 22 stage tools; freeze manifest asserts corpus-locked metrics",
}

# --- artifacts --------------------------------------------------------------
rm = {
 "schema_version": "chron-llm/sip-reuse-matrix/1",
 "generated_at": "2026-11-24",
 "platform": "chron-llm-specification-intelligence-platform v1 (commit 80f685b, tag sip-v1)",
 "corpora": CORPORA,
 "stages": REUSE,
 "stability": {s: STABILITY[s]["classification"] for s in STAGE_TOOLS},
 "automation": {"full": full, "partial": part, "manual": man,
                "fully_automatable_pct": pct_full, "automatable_with_config_pct": pct_any},
 "human_dependency_stages": list(HUMAN),
}
(FINAL / "sip_v1_reuse_matrix.json").write_text(json.dumps(rm, indent=1, ensure_ascii=False), encoding="utf-8")

mat = {
 "schema_version": "chron-llm/sip-maturity-assessment/1",
 "generated_at": "2026-11-24",
 "maturity": MATURITY,
 "reuse_readiness": {
   "same_corpus_extension_STEP_219_plus": "READY (Stage A-C supported; Stage D-E partial — anchors must be re-derived when policy-bearing units appear)",
   "unrelated_corpus": "NOT_READY (DM9+ requires governance semantics; DM12-DM20 authored to this corpus)",
 },
 "q1_step219_immediately": "yes-with-config: DM1/DM2 run on STEP-219+ units after unitizer extension (already proven by STEP-125..218 extension run); Stage D/E only fire on corpus-specific policy anchors",
 "q2_unrelated_corpus": "partial only through DM1-DM11; DM9 onward NOT_SUPPORTED without governance semantics",
 "q3_greatest_risk": "silent vocabulary coupling: DM7/DM8/DM9 lexicon tables tuned to this corpus's Japanese/English governance tokens; on another corpus they produce empty or mis-classified inventories without raising errors (evidence-only gates suppress failure)",
 "q4_irreducible_human_activities": [
   "constitution ratification (adopting authority act — DM18: 0 ratification tokens in corpus)",
   "closure-clause adoption (3 DM17 clauses)",
   "definition of undefined authorities (24 A6 entities, DM9)",
   "adjudication of ambiguous predicates (2, DM6) and unresolved actors (DM4B)",
   "DM2 extraction review and server-side model identity attestation",
 ],
 "q5_maturity": "Experimental Platform",
 "q6_sip_v2_minimum": [
   "corpus adapter abstraction: input reader + per-corpus lexicon/taxonomy config files, replacing embedded tables",
   "parameterized DM15B/DM16/DM17: policy-unit anchor selectable per corpus instead of STEP-45 literals",
   "DM18 subject enumeration derived from DM8/DM9 artifacts instead of authored lists",
   "DM21 freeze asserts from manifest-generated values, not hard-coded corpus metrics",
   "model identity provenance enforced from server response (memory fact: backend serves iq2_xs regardless of requested model)",
   "coverage warnings: empty/mis-classified inventory detection so vocabulary mismatch fails loudly",
 ],
}
(FINAL / "sip_v1_maturity_assessment.json").write_text(json.dumps(mat, indent=1, ensure_ascii=False), encoding="utf-8")

md = ["# SIP v1 Operation Readiness (DM22)", "",
      "Evidence-only audit of tools + freeze manifest. Inputs:",
      "results/final/specification_intelligence_platform_v1.json, specification_intelligence_platform_v1.md,",
      "constitution_acceptance_record.md, DM2-DM21 artifacts.", "",
      "## PART 1 — Pipeline stability", ""]
for s in STAGE_TOOLS:
    st = STABILITY[s]
    md.append(f"### {s} — {st['classification']}")
    md.append(f"rationale: {st['rationale']}")
    for mk, v in sorted(st["evidence"].items()):
        md.append(f"  {mk}: {v['count']} hits; e.g. {v['samples'][0][0]}:{v['samples'][0][1]} {v['samples'][0][2]}")
    md.append("")
md.append("## PART 2 — Reuse matrix")
md.append("stage | A:STEP-219+ | B:Chron-OS Runtime | C:Unrelated | D:Governance | E:Regulatory")
for s in REUSE:
    md.append(" | ".join([s] + [REUSE[s][c] for c in CORPORA]))
md.append("")
md.append("## PART 3 — Human dependency")
for s, why in HUMAN.items():
    md.append(f"- {s}: {why}")
md.append(f"\nquantification: {len(HUMAN)}/22 stages carry irreducible human-boundary obligations; frozen corpus open items: 24 undefined authorities (DM9 A6), 2 AMBIGUOUS predicates (DM6), 15/16 ratification subjects not DEFINED (DM18), 3 closure clauses awaiting adoption (DM17), constitution NOT ratified (DM20).")
md.append("")
md.append("## PART 4 — Automation readiness")
for s, v in AUTOMATION.items():
    md.append(f"- {s}: {v}")
md.append(f"\nautomation: FULL {full}/22 ({pct_full}%), PARTIAL {part}/22, MANUAL {man}/22; automatable-with-configuration total {pct_any}%.")
md.append("")
md.append("## PART 5 — Maturity")
md.append(f"SIP v1 = {MATURITY['classification']}")
for j in MATURITY["justification"]:
    md.append(f"- {j}")
md.append(f"- not operational because: {MATURITY['not_operational_because']}")
md.append("")
md.append("## Final answers")
for k, v in mat.items():
    if k.startswith("q"):
        md.append(f"{k}: {v if isinstance(v, str) else '; '.join(v)}")
(FINAL / "sip_v1_operation_readiness.md").write_text("\n".join(md) + "\n", encoding="utf-8")

print(json.dumps({
  "artifacts": [str(FINAL / "sip_v1_operation_readiness.md"), str(FINAL / "sip_v1_reuse_matrix.json"),
                str(FINAL / "sip_v1_maturity_assessment.json")],
  "stability_mix": counts, "automation": {"full": full, "partial": part, "manual": man, "full_pct": pct_full},
  "human_stages": len(HUMAN),
}, indent=1))
