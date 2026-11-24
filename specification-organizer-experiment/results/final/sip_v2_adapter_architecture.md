# SIP v2 Adapter Architecture (DM23)

Design only; Stage A-E pipeline unchanged. Derived from DM22 findings + literal scan of DM1-DM21 tool sources.

## Hardcoded assumption census (live scan)

- cjk_vocab_literal: 404
- line_anchor_tuple: 65
- step_literal: 65
- result_path_const: 127
- metric_literal: 48
- schema_const: 25
- total hardcoded assumption lines: 734

per-stage distribution:
- DM1: {'step_literal': 4, 'schema_const': 1, 'metric_literal': 1}
- DM10: {'cjk_vocab_literal': 18, 'step_literal': 2, 'result_path_const': 2, 'schema_const': 1}
- DM11: {'cjk_vocab_literal': 26, 'schema_const': 1}
- DM12: {'cjk_vocab_literal': 39, 'step_literal': 4, 'schema_const': 3}
- DM13: {'cjk_vocab_literal': 33, 'step_literal': 3, 'metric_literal': 1, 'schema_const': 2}
- DM14A: {'cjk_vocab_literal': 9, 'step_literal': 2, 'metric_literal': 1}
- DM15: {'cjk_vocab_literal': 31, 'step_literal': 3, 'result_path_const': 1, 'metric_literal': 6}
- DM15B: {'cjk_vocab_literal': 24, 'step_literal': 10, 'result_path_const': 1, 'metric_literal': 1}
- DM16: {'cjk_vocab_literal': 28, 'step_literal': 5, 'result_path_const': 2, 'metric_literal': 3}
- DM17: {'cjk_vocab_literal': 55, 'line_anchor_tuple': 27, 'step_literal': 10, 'result_path_const': 1}
- DM18: {'cjk_vocab_literal': 25, 'line_anchor_tuple': 12, 'step_literal': 4, 'result_path_const': 2, 'metric_literal': 1}
- DM19: {'cjk_vocab_literal': 20, 'line_anchor_tuple': 12, 'result_path_const': 2, 'metric_literal': 1}
- DM2: {'step_literal': 5, 'schema_const': 2, 'result_path_const': 1, 'metric_literal': 1}
- DM20: {'cjk_vocab_literal': 13, 'line_anchor_tuple': 14, 'step_literal': 1, 'result_path_const': 1, 'metric_literal': 4}
- DM21: {'step_literal': 4, 'result_path_const': 56, 'metric_literal': 12}
- DM3: {'cjk_vocab_literal': 19, 'result_path_const': 7, 'metric_literal': 1, 'schema_const': 2}
- DM4: {'cjk_vocab_literal': 4, 'result_path_const': 5, 'metric_literal': 2, 'schema_const': 1}
- DM4B: {'cjk_vocab_literal': 7, 'result_path_const': 5, 'schema_const': 1}
- DM4C: {'cjk_vocab_literal': 13, 'result_path_const': 7, 'schema_const': 2}
- DM5: {'result_path_const': 6, 'metric_literal': 3, 'schema_const': 1}
- DM6: {'cjk_vocab_literal': 3, 'result_path_const': 7, 'metric_literal': 2, 'schema_const': 1}
- DM7: {'cjk_vocab_literal': 5, 'step_literal': 1, 'result_path_const': 7, 'metric_literal': 2, 'schema_const': 1}
- DM8: {'cjk_vocab_literal': 8, 'result_path_const': 7, 'metric_literal': 1, 'schema_const': 1}
- DM9: {'cjk_vocab_literal': 24, 'step_literal': 2, 'result_path_const': 7, 'schema_const': 1}
- env_p2: {'step_literal': 1, 'metric_literal': 1}
- final_adjudication: {'schema_const': 1}
- validate_a0d_freeze: {'metric_literal': 4}

## PART 1 — Vocabulary layer
Corpus-specific vocabularies found in source (counts = CJK literal lines):
- DM3: 19 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM4: 4 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM4B: 7 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM4C: 13 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM7: 5 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM8: 8 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM9: 24 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM12: 39 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM15: 31 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM16: 28 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)
- DM17: 55 literal lines (modality/actor/invariant/state/entity/tier/layer lexicons)

## PART 2 — Unitization layer
- corpus layout assumption: md_sheets glob + ledger/units path -> unitizer_adapter.root_glob
- step assumption: STEP-n numbering -> unitizer.unit_id_scheme
- chapter assumption: chapter/section rules -> unitizer.chapter_rule
- line anchoring assumption: 65 hard-coded (file, line) tuples -> anchors.citation_registry=computed

## PART 3 — Classification layer
DM2/DM3/DM4/DM4C extraction rules separated from corpus definitions via classification_adapter: every surface-term lexicon becomes config; canonical algebra stays in core (must/must_not/authorize, prohibition/requirement/authority/invariant).

## PART 4 — Evidence layer
Universal (core layer):
- fact quad (actor, subject, predicate, object) — DM3 output schema, format-agnostic
- modality algebra {must, must_not, authorize} — DM6 predicate inventory, DM5 IR node types
- IR node types (prohibition, requirement, authority, invariant) — DM5, SBCL-verified
- inventory aggregation with declared classes + UNDEFINED/AMBIGUOUS preservation — DM4B/DM6/DM9/DM10
- state consolidation from candidates with evidence gates — DM10
- transition evidence scan (endpoint-pair search, edges may be 0) — DM11
- verbatim citation preservation + line anchoring + sha256 checksums — DM12..DM21 discipline
- evidence-only adjudication: inference forbidden, contradictions preserved
- deterministic verify gates + manifest freeze (sha256 manifest, tag)
Corpus-specific (corpus layer): authored constitution layers (DM12), policy-unit identity (DM15B), closure clause wording (DM17), ratification subject enumeration (DM18), freeze metric values (DM21).

## PART 5 — Minimal SIP v2 architecture
adapter layer (per corpus, config file chron-llm/sip-corpus-config/1): unitizer_adapter, backend_adapter, classification_adapter, anchor_adapter, constitution_adapter
core layer (unchanged code): DM5, DM6, DM10, DM11 + verify/gate/freeze machinery + universal primitives above
corpus layer (per corpus, authored evidence documents): DM12 reconstruction + DM13/DM14A criteria + DM15B/16/17 anchors + DM18 subjects + DM20 record + DM21 manifest, all generated from config + upstream artifacts
Stage A-E sequence unchanged; only their inputs move from literals to config.
