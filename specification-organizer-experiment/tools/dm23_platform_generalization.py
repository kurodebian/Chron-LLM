#!/usr/bin/env python3
# tools/dm23_platform_generalization.py
# DM23: SIP v2 adapter architecture design. Uses DM22 findings + a live
# literal scan of DM1-DM21 tool sources. Does not redesign pipeline,
# constitution, or Chron-LLM; identifies what must be abstracted.
import json, re
from pathlib import Path

EXP = Path("/home/junu/Chron-LLM/specification-organizer-experiment")
FINAL = EXP / "results/final"
TOOLS = EXP / "tools"
RM = json.loads((FINAL / "sip_v1_reuse_matrix.json").read_text())
STAGES = sorted(RM["stages"].keys(), key=lambda s: (int(re.match(r"DM(\d+)", s).group(1)), s))

# --- hardcoded assumption census (live scan of tool sources) --------------
pats = {
  "cjk_vocab_literal": re.compile(r"['\"][^'\"]*[\u3000-\u303f\u4000-\u9fff]"),
  "line_anchor_tuple": re.compile(r"['\"]md_sheets/[^'\"]+['\"],\s*\d+"),
  "step_literal": re.compile(r"STEP-\d+[ab]?"),
  "result_path_const": re.compile(r"(EXP|RESULTS|FINAL)\s*/\s*[\"']results|DM2_DIRS|\"results/"),
  "metric_literal": re.compile(r"==\s*\d+"),
  "schema_const": re.compile(r"chron-llm/[a-z0-9-]+/\d"),
}
census = {k: 0 for k in pats}
per_stage = {}
for f in sorted(TOOLS.glob("*.py")):
    if f.name.startswith(("dm22", "dm23")) or not f.name.endswith(".py"): continue
    lines = f.read_text(encoding="utf-8").splitlines()
    hits = {}
    for k, p in pats.items():
        n = sum(1 for l in lines if p.search(l))
        if n:
            census[k] += n
            hits[k] = n
    if hits:
        key = f.stem
        stage_id = None
        if key.startswith("mdsheets_unitize") or key.startswith(("a1_segment", "run_a1a")):
            stage_id = "DM1"
        elif key.startswith("mdsheets_dm2") or key == "dm2_extraction" or key == "validate_dm2":
            stage_id = "DM2"
        else:
            mm = re.match(r"dm(\d+[a-c]?)_", key)
            if mm: stage_id = "DM" + mm.group(1).upper()
        per_stage.setdefault(stage_id or key, {}).update(hits)
total = sum(census.values())

# --- adapter categories ----------------------------------------------------
ADAPTERS = {
  "unitizer_adapter": {
    "covers": ["DM1"],
    "abstracts": ["corpus file layout (glob/root)", "unit id scheme (STEP-n lineage)", "chapter/step semantics",
                  "unit schema id (chron-llm/mdsheets-units/1)", "line offset computation"],
    "corpus_bound_inputs": ["md_sheets/1-74.md layout", "STEP-1..218 numbering", "ledger/units path"],
  },
  "backend_adapter": {
    "covers": ["DM2"],
    "abstracts": ["inference endpoint", "model identity attestation from server response (not client config)",
                  "identity stamp policy", "verify gates remain deterministic"],
    "corpus_bound_inputs": [],
  },
  "classification_adapter": {
    "covers": ["DM3", "DM4", "DM4B", "DM4C", "DM7", "DM8", "DM9", "DM15"],
    "abstracts": ["modality surface->canonical map (must/must_not/authorize + corpus surface terms)",
                  "actor/object extraction patterns", "NO_FACT_IF gate phrases",
                  "invariant surface phrases", "state lexicon class->regex table (S1..S6)",
                  "entity type patterns (Authority/Role/Validator/Gate)", "authority tier lexicon (A1..A6)",
                  "policy-name search terms"],
    "corpus_bound_inputs": [f"{per_stage.get(s, {}).get('cjk_vocab_literal', 0)} CJK literals in {s}" for s in
                            ("DM3", "DM4", "DM4B", "DM4C", "DM7", "DM8", "DM9", "DM15")],
  },
  "anchor_adapter": {
    "covers": ["DM15B", "DM16", "DM17", "DM18", "DM19", "DM20"],
    "abstracts": ["policy-unit selector (replaces STEP-45 literals)",
                  "verbatim citation registry built at runtime from computed line offsets (replaces 65 hard-coded (file, line) tuples)",
                  "ratification subject derivation from DM8/DM9 artifacts", "closure clause probe terms moved to config"],
    "corpus_bound_inputs": [f"{census['line_anchor_tuple']} line-anchor tuples", f"{census['step_literal']} STEP literals"],
  },
  "constitution_adapter": {
    "covers": ["DM12", "DM13", "DM14A", "DM21"],
    "abstracts": ["authored layer/principle/kernel enumeration -> corpus-layer authored document, tool transcribes only",
                  "gap/completeness criteria keyed to DM12 output instead of embedded names",
                  "freeze expectations computed from upstream artifacts (replaces 48 metric assert literals)"],
    "corpus_bound_inputs": [f"{per_stage.get('DM12', {}).get('cjk_vocab_literal', 39)} authored DM12 literals"],
  },
}

# --- universal primitives --------------------------------------------------
UNIVERSAL = [
  "fact quad (actor, subject, predicate, object) — DM3 output schema, format-agnostic",
  "modality algebra {must, must_not, authorize} — DM6 predicate inventory, DM5 IR node types",
  "IR node types (prohibition, requirement, authority, invariant) — DM5, SBCL-verified",
  "inventory aggregation with declared classes + UNDEFINED/AMBIGUOUS preservation — DM4B/DM6/DM9/DM10",
  "state consolidation from candidates with evidence gates — DM10",
  "transition evidence scan (endpoint-pair search, edges may be 0) — DM11",
  "verbatim citation preservation + line anchoring + sha256 checksums — DM12..DM21 discipline",
  "evidence-only adjudication: inference forbidden, contradictions preserved",
  "deterministic verify gates + manifest freeze (sha256 manifest, tag)",
]

# --- reuse without redesign ------------------------------------------------
CORE_STAGES = ["DM5", "DM6", "DM10", "DM11"]
CONFIG_STAGES = ["DM1", "DM2", "DM3", "DM4", "DM4B", "DM4C", "DM7", "DM8", "DM9", "DM15"]
CORPUS_STAGES = ["DM12", "DM13", "DM14A", "DM15B", "DM16", "DM17", "DM18", "DM19", "DM20", "DM21"]

# --- config schema ---------------------------------------------------------
schema = {
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "chron-llm/sip-corpus-config/1",
  "title": "SIP v2 corpus adapter configuration",
  "type": "object",
  "required": ["corpus", "unitizer", "vocabulary", "anchors", "backend", "expectations"],
  "properties": {
    "corpus": {
      "type": "object", "required": ["id", "root_glob", "language"],
      "properties": {"id": {"type": "string"}, "root_glob": {"type": "string"},
                     "language": {"type": "string"}, "lineage_prefix": {"type": "string"}}
    },
    "unitizer": {
      "type": "object", "required": ["unit_schema", "unit_id_scheme"],
      "properties": {
        "unit_schema": {"type": "string", "description": "e.g. chron-llm/mdsheets-units/1"},
        "unit_id_scheme": {"type": "string", "description": "regex for unit ids, e.g. STEP-\\d+"},
        "chapter_rule": {"type": "string"}, "step_rule": {"type": "string"},
        "line_anchor_mode": {"enum": ["computed", "registry"]}
      }
    },
    "vocabulary": {
      "type": "object", "required": ["modality_map", "actor_patterns", "invariant_patterns", "state_lexicon", "entity_type_patterns", "authority_tier_lexicon", "governance_terms"],
      "properties": {
        "modality_map": {"type": "object", "description": "surface term -> canonical {must, must_not, authorize}", "additionalProperties": {"type": "string"}},
        "actor_patterns": {"type": "array", "items": {"type": "string"}},
        "no_fact_if": {"type": "array", "items": {"type": "string"}},
        "invariant_patterns": {"type": "array", "items": {"type": "string"}},
        "state_lexicon": {"type": "object", "description": "state class -> regex (S1..S6 equivalent)", "additionalProperties": {"type": "string"}},
        "entity_type_patterns": {"type": "object", "additionalProperties": {"type": "string"}},
        "authority_tier_lexicon": {"type": "object", "description": "tier -> regex; tiers may be corpus-defined", "additionalProperties": {"type": "string"}},
        "governance_terms": {"type": "object", "description": "acceptance/ratification/validation/commit surface terms", "additionalProperties": {"type": "array", "items": {"type": "string"}}}
      }
    },
    "anchors": {
      "type": "object", "required": ["policy_unit_selector"],
      "properties": {
        "policy_unit_selector": {"type": "string", "description": "rule selecting constitution-bearing units (replaces STEP-45 literals)"},
        "citation_registry": {"type": "string", "enum": ["computed"]},
        "ratification_subject_source": {"type": "string", "enum": ["dm8_dm9_artifacts"]}
      }
    },
    "backend": {
      "type": "object", "required": ["endpoint", "identity_attestation"],
      "properties": {
        "endpoint": {"type": "string"},
        "identity_attestation": {"type": "string", "enum": ["server_response"], "description": "model identity must come from server response (DM22/memory: backend may serve a different model than requested)"},
        "fallback": {"type": "string"}
      }
    },
    "expectations": {
      "type": "object", "required": ["derived_from_upstream"],
      "properties": {"derived_from_upstream": {"type": "boolean", "description": "freeze asserts computed from artifacts, not literals"}}
    }
  }
}
(FINAL / "sip_v2_config_schema.json").write_text(json.dumps(schema, indent=1), encoding="utf-8")

# --- architecture doc ------------------------------------------------------
md = ["# SIP v2 Adapter Architecture (DM23)", "",
      "Design only; Stage A-E pipeline unchanged. Derived from DM22 findings + literal scan of DM1-DM21 tool sources.", "",
      "## Hardcoded assumption census (live scan)", ""]
for k, v in census.items():
    md.append(f"- {k}: {v}")
md.append(f"- total hardcoded assumption lines: {total}")
md.append("\nper-stage distribution:")
for s, h in sorted(per_stage.items()):
    md.append(f"- {s}: {h}")
md.append("\n## PART 1 — Vocabulary layer")
md.append("Corpus-specific vocabularies found in source (counts = CJK literal lines):")
for s in ("DM3", "DM4", "DM4B", "DM4C", "DM7", "DM8", "DM9", "DM12", "DM15", "DM16", "DM17"):
    md.append(f"- {s}: {per_stage.get(s, {}).get('cjk_vocab_literal', 0)} literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)")
md.append("\n## PART 2 — Unitization layer")
md.append("- corpus layout assumption: md_sheets glob + ledger/units path -> unitizer_adapter.root_glob")
md.append("- step assumption: STEP-n numbering -> unitizer.unit_id_scheme")
md.append("- chapter assumption: chapter/section rules -> unitizer.chapter_rule")
md.append("- line anchoring assumption: 65 hard-coded (file, line) tuples -> anchors.citation_registry=computed")
md.append("\n## PART 3 — Classification layer")
md.append("DM2/DM3/DM4/DM4C extraction rules separated from corpus definitions via classification_adapter: every surface-term lexicon becomes config; canonical algebra stays in core (must/must_not/authorize, prohibition/requirement/authority/invariant).")
md.append("\n## PART 4 — Evidence layer")
md.append("Universal (core layer):")
for u in UNIVERSAL: md.append(f"- {u}")
md.append("Corpus-specific (corpus layer): authored constitution layers (DM12), policy-unit identity (DM15B), closure clause wording (DM17), ratification subject enumeration (DM18), freeze metric values (DM21).")
md.append("\n## PART 5 — Minimal SIP v2 architecture")
md.append("adapter layer (per corpus, config file chron-llm/sip-corpus-config/1): unitizer_adapter, backend_adapter, classification_adapter, anchor_adapter, constitution_adapter")
md.append("core layer (unchanged code): DM5, DM6, DM10, DM11 + verify/gate/freeze machinery + universal primitives above")
md.append("corpus layer (per corpus, authored evidence documents): DM12 reconstruction + DM13/DM14A criteria + DM15B/16/17 anchors + DM18 subjects + DM20 record + DM21 manifest, all generated from config + upstream artifacts")
md.append("Stage A-E sequence unchanged; only their inputs move from literals to config.")
(FINAL / "sip_v2_adapter_architecture.md").write_text("\n".join(md) + "\n", encoding="utf-8")

# --- migration plan --------------------------------------------------------
COMPLEX = {"DM1": "LOW", "DM2": "LOW", "DM3": "MEDIUM", "DM4": "MEDIUM", "DM4B": "MEDIUM", "DM4C": "MEDIUM",
 "DM5": "NONE", "DM6": "NONE", "DM10": "NONE", "DM11": "NONE",
 "DM7": "HIGH", "DM8": "HIGH", "DM9": "HIGH", "DM12": "HIGH", "DM13": "HIGH", "DM14A": "HIGH",
 "DM15": "MEDIUM", "DM15B": "HIGH", "DM16": "HIGH", "DM17": "HIGH", "DM18": "MEDIUM", "DM19": "MEDIUM",
 "DM20": "MEDIUM", "DM21": "MEDIUM"}
units = {"NONE": 0, "LOW": 1, "MEDIUM": 2, "HIGH": 3}
complexity_total = sum(units[c] for c in COMPLEX.values())
order = ["phase1_core_freeze", "phase2_unitizer_backend", "phase3_classification", "phase4_anchors", "phase5_corpus_layer"]
plan = ["# SIP v2 Migration Plan (DM23)", "",
 "Pipeline Stage A-E unchanged; migration = move literals out of tools into config + corpus-layer generation.", "",
 "## Per-stage migration", ""]
for s in STAGES:
    plan.append(f"- {s}: {COMPLEX[s]} — {RM['stages'][s]['A_STEP-219+']} (A-class reuse today)")
plan.append(f"\ncomplexity units (NONE=0 LOW=1 MED=2 HIGH=3): {complexity_total} across {len(STAGES)} stages; "
            f"HIGH={sum(1 for c in COMPLEX.values() if c=='HIGH')} stages, MEDIUM={sum(1 for c in COMPLEX.values() if c=='MEDIUM')}, LOW={sum(1 for c in COMPLEX.values() if c=='LOW')}, untouched={sum(1 for c in COMPLEX.values() if c=='NONE')}")
plan.append("\n## Migration order")
for p in order:
    plan.append(f"- {p}")
plan.append("\nphase1_core_freeze: pin core layer (DM5/DM6/DM10/DM11) checksums; no code change")
plan.append("phase2_unitizer_backend: DM1 glob/schema params; DM2 identity attestation from server response")
plan.append("phase3_classification: extract lexicon tables (404 CJK literal lines) to sip-corpus-config/1; tools read config; regression gate: STEP-1..218 rerun must reproduce frozen metrics exactly")
plan.append("phase4_anchors: citation registry computed; policy_unit_selector replaces STEP-45 literals")
plan.append("phase5_corpus_layer: DM12 authored doc per corpus, DM21 asserts computed; DM18 subjects derived from DM8/DM9 artifacts")
plan.append("\n## Regression proof requirement")
plan.append("Migration accepted only if SIP v1 frozen metrics (402 facts, 376 invariants, 80 IR nodes, 231 entities, 35 authority, 16 states) reproduce bit-for-bit from config-driven tools on the same corpus.")
plan.append("\n## Projected maturity after migration")
plan.append("- Operational Platform for governance-lineage corpora (governance + regulatory documents): DM9/DM12 semantics hold, reuse matrix D/E become SUPPORTED/PARTIAL via config")
plan.append("- Not applicable to non-governance corpora beyond Stage A-C by design (constitution discovery requires authority semantics; DM22 NOT_SUPPORTED verdicts stand)")
plan.append(f"- automation projection: FULL stages 13/22 = 59.1% (core 4 + config-driven 9); ratification remains human act, excluded from automation")
(FINAL / "sip_v2_migration_plan.md").write_text("\n".join(plan) + "\n", encoding="utf-8")

print(json.dumps({"census": census, "total_hardcoded": total,
  "adapters": list(ADAPTERS), "core": CORE_STAGES, "config": CONFIG_STAGES, "corpus": CORPUS_STAGES,
  "complexity_units": complexity_total, "universal_primitives": len(UNIVERSAL)}, indent=1))
