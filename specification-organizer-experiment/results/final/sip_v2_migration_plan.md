# SIP v2 Migration Plan (DM23)

Pipeline Stage A-E unchanged; migration = move literals out of tools into config + corpus-layer generation.

## Per-stage migration

- DM1: LOW — SUPPORTED (A-class reuse today)
- DM2: LOW — SUPPORTED (A-class reuse today)
- DM3: MEDIUM — SUPPORTED (A-class reuse today)
- DM4: MEDIUM — SUPPORTED (A-class reuse today)
- DM4B: MEDIUM — SUPPORTED (A-class reuse today)
- DM4C: MEDIUM — SUPPORTED (A-class reuse today)
- DM5: NONE — SUPPORTED (A-class reuse today)
- DM6: NONE — SUPPORTED (A-class reuse today)
- DM7: HIGH — SUPPORTED (A-class reuse today)
- DM8: HIGH — SUPPORTED (A-class reuse today)
- DM9: HIGH — SUPPORTED (A-class reuse today)
- DM10: NONE — SUPPORTED (A-class reuse today)
- DM11: NONE — SUPPORTED (A-class reuse today)
- DM12: HIGH — PARTIAL (A-class reuse today)
- DM13: HIGH — PARTIAL (A-class reuse today)
- DM14A: HIGH — PARTIAL (A-class reuse today)
- DM15: MEDIUM — SUPPORTED (A-class reuse today)
- DM15B: HIGH — PARTIAL (A-class reuse today)
- DM16: HIGH — PARTIAL (A-class reuse today)
- DM17: HIGH — PARTIAL (A-class reuse today)
- DM18: MEDIUM — PARTIAL (A-class reuse today)
- DM19: MEDIUM — PARTIAL (A-class reuse today)
- DM20: MEDIUM — PARTIAL (A-class reuse today)
- DM21: MEDIUM — PARTIAL (A-class reuse today)

complexity units (NONE=0 LOW=1 MED=2 HIGH=3): 47 across 24 stages; HIGH=9 stages, MEDIUM=9, LOW=2, untouched=4

## Migration order
- phase1_core_freeze
- phase2_unitizer_backend
- phase3_classification
- phase4_anchors
- phase5_corpus_layer

phase1_core_freeze: pin core layer (DM5/DM6/DM10/DM11) checksums; no code change
phase2_unitizer_backend: DM1 glob/schema params; DM2 identity attestation from server response
phase3_classification: extract lexicon tables (404 CJK literal lines) to sip-corpus-config/1; tools read config; regression gate: STEP-1..218 rerun must reproduce frozen metrics exactly
phase4_anchors: citation registry computed; policy_unit_selector replaces STEP-45 literals
phase5_corpus_layer: DM12 authored doc per corpus, DM21 asserts computed; DM18 subjects derived from DM8/DM9 artifacts

## Regression proof requirement
Migration accepted only if SIP v1 frozen metrics (402 facts, 376 invariants, 80 IR nodes, 231 entities, 35 authority, 16 states) reproduce bit-for-bit from config-driven tools on the same corpus.

## Projected maturity after migration
- Operational Platform for governance-lineage corpora (governance + regulatory documents): DM9/DM12 semantics hold, reuse matrix D/E become SUPPORTED/PARTIAL via config
- Not applicable to non-governance corpora beyond Stage A-C by design (constitution discovery requires authority semantics; DM22 NOT_SUPPORTED verdicts stand)
- automation projection: FULL stages 13/22 = 59.1% (core 4 + config-driven 9); ratification remains human act, excluded from automation
