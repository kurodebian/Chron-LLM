# SIP v1 Operation Readiness (DM22)

Evidence-only audit of tools + freeze manifest. Inputs:
results/final/specification_intelligence_platform_v1.json, specification_intelligence_platform_v1.md,
constitution_acceptance_record.md, DM2-DM21 artifacts.

## PART 1 — Pipeline stability

### DM1 — CORPUS_SPECIFIC
rationale: unitizer binds md_sheets layout + chron-llm/mdsheets-units schema; a1a LLM segmentation path is corpus-bound
  corpus_path: 78 hits; e.g. tools/run_a1a_corpus.py:2 # tools/run_a1a_corpus.py
  external_llm: 7 hits; e.g. tools/a1_segment.py:10 from tools.llm_backend import (
  human_boundary: 2 hits; e.g. tools/mdsheets_unitize.py:23 segmentation evidence only. ARTIFACT_EXISTENCE != NORMATIVE_ADOPTION /
  vocab_literal: 6 hits; e.g. tools/mdsheets_unitize_ext.py:28 - ledger/corpus_manifest_mdsheets_ext.json  (CORPUS-FREEZE-MDSHEETS-02)

### DM2 — EXPERIMENTAL
rationale: extraction routed through external inference backend; model identity provenance unverified (server answers from iq2_xs regardless of requested model)
  corpus_path: 46 hits; e.g. tools/mdsheets_dm2_runner.py:2 # tools/mdsheets_dm2_runner.py
  external_llm: 12 hits; e.g. tools/mdsheets_dm2_runner.py:263 Grounded in measured backend facts (Strata /health 2026-10-27:
  human_boundary: 22 hits; e.g. tools/mdsheets_dm2_runner.py:34 provenance (schema-pass / semantic-pass) in report.json
  vocab_literal: 4 hits; e.g. tools/mdsheets_dm2_runner.py:137 """Gate steps are deterministic from the artifact. P1 uses the recorded

### DM3 — CONDITIONAL
rationale: extraction/probe rules tuned to corpus language; upstream result paths hard-coded
  corpus_path: 4 hits; e.g. tools/dm3_extract.py:28 DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
  human_boundary: 11 hits; e.g. tools/dm3_extract.py:5 provenance. Every emitted fact is verbatim-traceable to source_text,
  vocab_literal: 3 hits; e.g. tools/dm3_extract.py:9 Gates (NO_FACT_IF):

### DM4 — CONDITIONAL
rationale: extraction/probe rules tuned to corpus language; upstream result paths hard-coded
  corpus_path: 1 hits; e.g. tools/dm4_resolve.py:28 DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
  human_boundary: 1 hits; e.g. tools/dm4_resolve.py:2 """DM4 actor resolution for DM3 actor_absent holds — explicit evidence only.
  vocab_literal: 2 hits; e.g. tools/dm4_resolve.py:34 "Kernel": "Kernel", "Validator": "Validator", "Executor": "Executor",

### DM4B — CONDITIONAL
rationale: extraction/probe rules tuned to corpus language; upstream result paths hard-coded
  corpus_path: 1 hits; e.g. tools/dm4b_adjudicate.py:28 DM2_DIRS = ["results/mdsheets-dm2", "results/mdsheets-dm2-ext"]
  human_boundary: 10 hits; e.g. tools/dm4b_adjudicate.py:2 """DM4b adjudication of medium-confidence (parent-heading) actor assignments.
  vocab_literal: 3 hits; e.g. tools/dm4b_adjudicate.py:14 lexicon). Generic concept words like 権限 are NOT actor names and are excluded.

### DM4C — CONDITIONAL
rationale: extraction/probe rules tuned to corpus language; upstream result paths hard-coded
  human_boundary: 4 hits; e.g. tools/dm4c_invariants.py:29 DM4B_ADJ = EXP / "results/dm4/dm4_actor_adjudication.json"
  vocab_literal: 2 hits; e.g. tools/dm4c_invariants.py:36 ("I3 Authority", ["権限", "認可", "承認主体", "職務分離", "authority", "委譲", "境界"]),

### DM5 — STABLE
rationale: structural aggregation/validation over upstream artifacts; tool source contains no corpus input paths (marker counts below)
  human_boundary: 5 hits; e.g. tools/dm5_kernel_ir.py:5 1 invariant = 1 IR node; no node exists without full provenance
  vocab_literal: 1 hits; e.g. tools/dm5_kernel_ir.py:9 DM3 predicate token (authorize / must_not / must / defines) taken verbatim

### DM6 — STABLE
rationale: structural aggregation/validation over upstream artifacts; tool source contains no corpus input paths (marker counts below)
  human_boundary: 22 hits; e.g. tools/dm6_predicates.py:2 """DM6 predicate adjudication — canonical predicate semantics inventory.
  vocab_literal: 4 hits; e.g. tools/dm6_predicates.py:11 token must_not  (ProhibitionFact): forbidden-marker in assertion -> EXPLICIT, else AMBIG

### DM7 — CONDITIONAL
rationale: lexical taxonomy tables embedded in source (Japanese/English governance tokens, A1-A6 tiers)
  corpus_path: 1 hits; e.g. tools/dm7_states.py:211 identifier run, so tokens include non-state identifiers (LLM = actor, STEP-99 = step
  human_boundary: 15 hits; e.g. tools/dm7_states.py:12 CLASSIFY — ONLY IF EXPLICITLY SUPPORTED, else S6 Unknown:
  vocab_literal: 12 hits; e.g. tools/dm7_states.py:7 gate and lifecycle identifiers (ACCEPTANCE_SUSPENDED, FREEZE_READY, ...).

### DM8 — CONDITIONAL
rationale: lexical taxonomy tables embedded in source (Japanese/English governance tokens, A1-A6 tiers)
  corpus_path: 1 hits; e.g. tools/dm8_ontology.py:50 ("Record", ["台帳", "journal", "Journal", "ledger", "Ledger", "台帳", "記録台帳"]),
  human_boundary: 4 hits; e.g. tools/dm8_ontology.py:17 Conflicting or tied marker classes stay Unresolved (never adjudicated).
  vocab_literal: 11 hits; e.g. tools/dm8_ontology.py:14 TYPE PRIORITY: file name -> Artifact > actor field -> Role (検証者 -> Validator)

### DM9 — CONDITIONAL
rationale: lexical taxonomy tables embedded in source (Japanese/English governance tokens, A1-A6 tiers)
  corpus_path: 2 hits; e.g. tools/dm9_authority.py:361 | System | ENT-225 システム | A6 (role implementation explicitly not asserted: STEP-196) |
  human_boundary: 3 hits; e.g. tools/dm9_authority.py:74 CLASS_UNDEFINED_PHRASES = ["未確定", "未解決", "示さない", "別途確定"]
  vocab_literal: 49 hits; e.g. tools/dm9_authority.py:5 Tier A: dm8 entities typed Authority | Role | Validator | Gate

### DM10 — STABLE
rationale: structural aggregation/validation over upstream artifacts; tool source contains no corpus input paths (marker counts below)
  corpus_path: 2 hits; e.g. tools/dm10_state_model.py:16 (LLM = actor, STEP-99 = step reference, DRA-OPEN-14/T145-009/VDL-T-16 = ticket IDs)
  human_boundary: 7 hits; e.g. tools/dm10_state_model.py:19 the token name. dm8 entity_type == Gate maps class directly to S6 GateResult (input onto
  vocab_literal: 8 hits; e.g. tools/dm10_state_model.py:19 the token name. dm8 entity_type == Gate maps class directly to S6 GateResult (input onto

### DM11 — STABLE
rationale: structural aggregation/validation over upstream artifacts; tool source contains no corpus input paths (marker counts below)
  vocab_literal: 5 hits; e.g. tools/dm11_transition_evidence.py:11 T4 GateReference   : gate token (通過|ゲート|Gate|PASS|FAIL|PASS_WITH_CONDITIONS|IRC-G-R|CCC-

### DM12 — CORPUS_SPECIFIC
rationale: authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)
  corpus_path: 8 hits; e.g. tools/dm12_constitution.py:3 implicitly defined by STEP-1..STEP-218, using ONLY previously verified artifacts
  human_boundary: 15 hits; e.g. tools/dm12_constitution.py:4 (DM2-DM11 + results/final adjudication docs).
  vocab_literal: 32 hits; e.g. tools/dm12_constitution.py:74 ("Authority", ["権限", "Authority", "AUTHORIZ"]),

### DM13 — CORPUS_SPECIFIC
rationale: authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)
  corpus_path: 7 hits; e.g. tools/dm13_gap_closure.py:56 chapters = Path("../md_sheets/chapters_index.md").read_text(encoding="utf-8")
  human_boundary: 19 hits; e.g. tools/dm13_gap_closure.py:2 """DM13_CONSTITUTIONAL_GAP_CLOSURE_ADJUDICATION — adjudicate the 8 constitutional
  vocab_literal: 16 hits; e.g. tools/dm13_gap_closure.py:64 NON_A6 = [e["authority_name"] for e in dm9["entities"] if e["classification"] != "A6 Und

### DM14A — CORPUS_SPECIFIC
rationale: authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)
  corpus_path: 4 hits; e.g. tools/dm14a_completeness.py:56 for p in sorted((RESULTS / "mdsheets-dm2").glob("STEP-*.dm2.json"))
  human_boundary: 11 hits; e.g. tools/dm14a_completeness.py:3 REQUIRED / OPTIONAL / INTENTIONALLY_UNDEFINED / DEFERRED for constitutional
  vocab_literal: 3 hits; e.g. tools/dm14a_completeness.py:64 c_guard = cite(raw, "* Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない")

### DM15 — CONDITIONAL
rationale: policy-name search lexicon tuned to this corpus
  corpus_path: 4 hits; e.g. tools/dm15_policy_recovery.py:5 STEP-1..STEP-218, existence adjudication of its content inside the existing
  human_boundary: 8 hits; e.g. tools/dm15_policy_recovery.py:2 """DM15: Governance Policy recovery/adjudication.
  vocab_literal: 5 hits; e.g. tools/dm15_policy_recovery.py:16 / Exception Requester 承認権限, 最終的な禁止条件) that do NOT themselves

### DM15B — CORPUS_SPECIFIC
rationale: hard-coded STEP-45 anchors and verbatim corpus line offsets
  corpus_path: 12 hits; e.g. tools/dm15b_equivalence.py:2 """DM15B: STEP-45 equivalence to the deferred Governance Policy obligations.
  human_boundary: 3 hits; e.g. tools/dm15b_equivalence.py:8 computes equivalence_verdict. STEP-45 evidence only; every cited line verbatim
  step45_literal: 10 hits; e.g. tools/dm15b_equivalence.py:2 """DM15B: STEP-45 equivalence to the deferred Governance Policy obligations.
  vocab_literal: 6 hits; e.g. tools/dm15b_equivalence.py:14 NO unresolved-marker token (未確定 / 暫定 / 候補 / UNRESOLVED /

### DM16 — CORPUS_SPECIFIC
rationale: hard-coded STEP-45 anchors and verbatim corpus line offsets
  corpus_path: 8 hits; e.g. tools/dm16_step45_completeness.py:2 """DM16: unresolved elements blocking STEP-45 acceptance as Governance Policy v1.0.
  human_boundary: 7 hits; e.g. tools/dm16_step45_completeness.py:27 "requirement": ("closure:G1", ["P8"], "adjudication_anchor"),
  step45_literal: 15 hits; e.g. tools/dm16_step45_completeness.py:2 """DM16: unresolved elements blocking STEP-45 acceptance as Governance Policy v1.0.
  vocab_literal: 10 hits; e.g. tools/dm16_step45_completeness.py:26 "Governance Authority Registry": {

### DM17 — CORPUS_SPECIFIC
rationale: hard-coded STEP-45 anchors and verbatim corpus line offsets
  corpus_path: 37 hits; e.g. tools/dm17_closure_draft.py:4 Drafts the smallest normative additions allowing STEP-45 promotion to
  human_boundary: 7 hits; e.g. tools/dm17_closure_draft.py:80 "components": ["adjudication_anchor", "evidence_registry", "validation_gate_plane"],
  step45_literal: 9 hits; e.g. tools/dm17_closure_draft.py:4 Drafts the smallest normative additions allowing STEP-45 promotion to
  vocab_literal: 31 hits; e.g. tools/dm17_closure_draft.py:28 ("md_sheets/1-74.md", 12430),      # 権限レジストリ unconfirmed

### DM18 — CORPUS_SPECIFIC
rationale: hard-coded STEP-45 anchors and verbatim corpus line offsets
  corpus_path: 17 hits; e.g. tools/dm18_ratification_analysis.py:15 SHEETS = sorted(REPO.glob("md_sheets/*.md"))
  human_boundary: 28 hits; e.g. tools/dm18_ratification_analysis.py:2 """DM18: constitution ratification analysis — evidence only.
  step45_literal: 1 hits; e.g. tools/dm18_ratification_analysis.py:147 "status": "PARTIALLY_DEFINED", "evidence": "45.14-14 unresolved scope; kernel-side commi
  vocab_literal: 17 hits; e.g. tools/dm18_ratification_analysis.py:36 "note": "唯一の権限主体 for Canonical Commit (AUT-033, ADL-INV-01); corpus never links Kernel "

### DM19 — CORPUS_SPECIFIC
rationale: authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)
  corpus_path: 13 hits; e.g. tools/dm19_bootstrap_analysis.py:13 SHEETS = sorted(REPO.glob("md_sheets/*.md"))
  human_boundary: 9 hits; e.g. tools/dm19_bootstrap_analysis.py:2 """DM19: authority-of-authority adjudication — evidence only.
  vocab_literal: 10 hits; e.g. tools/dm19_bootstrap_analysis.py:30 "Bootstrap の実行主体には、Bootstrap だけを根拠とする Canonical History の書込み権限を与えない"),

### DM20 — CORPUS_SPECIFIC
rationale: authored layer/subject enumeration with corpus evidence anchors (md_sheets line refs)
  corpus_path: 19 hits; e.g. tools/dm20_acceptance_record.py:7 artifacts, with verbatim citations re-audited against md_sheets.
  human_boundary: 4 hits; e.g. tools/dm20_acceptance_record.py:4 Compiles final adjudications from DM12..DM19 artifacts into one acceptance
  vocab_literal: 4 hits; e.g. tools/dm20_acceptance_record.py:23 "root_authority": ("md_sheets/1-74.md", 25600, "正規履歴への Commit の唯一の権限主体"),

### DM21 — CORPUS_SPECIFIC
rationale: freeze asserts corpus-locked metric literals (402/376/80/231/35/16) and STEP-45 anchors
  corpus_path: 20 hits; e.g. tools/dm21_platform_freeze.py:30 dm1 = m("ledger/units/mdsheets_units.json")
  external_llm: 3 hits; e.g. tools/dm21_platform_freeze.py:231 "Corpus-specific parts are DM1 unitization and DM2 backend runner only; stages DM3..DM20
  human_boundary: 12 hits; e.g. tools/dm21_platform_freeze.py:35 dm4b = m("results/dm4/dm4_actor_adjudication.json")
  step45_literal: 7 hits; e.g. tools/dm21_platform_freeze.py:147 {"id": "DM15B", "purpose": "STEP-45 equivalence validation", "tools": ["tools/dm15b_equi

## PART 2 — Reuse matrix
stage | A:STEP-219+ | B:Chron-OS Runtime | C:Unrelated | D:Governance | E:Regulatory
DM1 | SUPPORTED | PARTIAL | PARTIAL | PARTIAL | PARTIAL
DM2 | SUPPORTED | PARTIAL | PARTIAL | PARTIAL | PARTIAL
DM3 | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM4 | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM4B | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM4C | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM5 | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED
DM6 | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED
DM7 | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM8 | SUPPORTED | PARTIAL | PARTIAL | SUPPORTED | PARTIAL
DM9 | SUPPORTED | PARTIAL | NOT_SUPPORTED | SUPPORTED | PARTIAL
DM10 | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED
DM11 | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED
DM12 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM13 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM14A | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM15 | SUPPORTED | NOT_SUPPORTED | NOT_SUPPORTED | SUPPORTED | PARTIAL
DM15B | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM16 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM17 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM18 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM19 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM20 | PARTIAL | NOT_SUPPORTED | NOT_SUPPORTED | PARTIAL | PARTIAL
DM21 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL

## PART 3 — Human dependency
- DM2: manual review of LLM extraction output; backend/model identity must come from server response
- DM4B: ambiguous actor classifications left unresolved (evidence-only policy)
- DM6: AMBIGUOUS predicate nodes (2 in frozen corpus) need adjudication to close
- DM7: multi-class tokens stay S6 Unknown; statehood not adjudicated by tool
- DM9: 24 undefined authorities (A6) require external definition
- DM12: constitution acceptance requires ratifying authority (DM18 finding)
- DM13: gap closure decisions are normative choices, not derivable
- DM14A: completion criteria acceptance requires authority decision
- DM16: closure sequence acceptance (3 clauses) requires approval
- DM17: drafted clauses await adoption; draft itself is not adopted
- DM18: adopting subject absent (0 ratification tokens in corpus); external authority required
- DM19: authority-of-authority rests on external authority premise

quantification: 12/22 stages carry irreducible human-boundary obligations; frozen corpus open items: 24 undefined authorities (DM9 A6), 2 AMBIGUOUS predicates (DM6), 15/16 ratification subjects not DEFINED (DM18), 3 closure clauses awaiting adoption (DM17), constitution NOT ratified (DM20).

## PART 4 — Automation readiness
- DM1: PARTIAL
- DM2: PARTIAL
- DM3: PARTIAL
- DM4: PARTIAL
- DM4B: PARTIAL
- DM4C: PARTIAL
- DM5: FULL
- DM6: FULL
- DM7: PARTIAL
- DM8: PARTIAL
- DM9: PARTIAL
- DM10: FULL
- DM11: FULL
- DM12: MANUAL
- DM13: PARTIAL
- DM14A: PARTIAL
- DM15: PARTIAL
- DM15B: MANUAL
- DM16: MANUAL
- DM17: MANUAL
- DM18: MANUAL
- DM19: PARTIAL
- DM20: PARTIAL
- DM21: MANUAL

automation: FULL 4/22 (16.7%), PARTIAL 14/22, MANUAL 6/22; automatable-with-configuration total 75.0%.

## PART 5 — Maturity
SIP v1 = Experimental Platform
- stage mix: {'CORPUS_SPECIFIC': 11, 'EXPERIMENTAL': 1, 'CONDITIONAL': 8, 'STABLE': 4}
- proven on exactly one corpus (STEP-1..218 md_sheets); corpus-locked assertions in DM21 freeze
- Stage A-C tools reusable with configuration (unit adapter + lexicon tables)
- Stage D-E tools embed authored enumerations and verbatim corpus anchors — not reusable without re-authoring
- DM2 extraction depends on external inference backend whose model identity provenance is unverified client-side
- evidence-only discipline enforced (no inference markers honored in all tools), so platform never fabricates closure; automation cannot close authority gaps
- not operational because: no corpus-adapter abstraction; corpus-specific literals in 11 of 22 stage tools; freeze manifest asserts corpus-locked metrics

## Final answers
q1_step219_immediately: yes-with-config: DM1/DM2 run on STEP-219+ units after unitizer extension (already proven by STEP-125..218 extension run); Stage D/E only fire on corpus-specific policy anchors
q2_unrelated_corpus: partial only through DM1-DM11; DM9 onward NOT_SUPPORTED without governance semantics
q3_greatest_risk: silent vocabulary coupling: DM7/DM8/DM9 lexicon tables tuned to this corpus's Japanese/English governance tokens; on another corpus they produce empty or mis-classified inventories without raising errors (evidence-only gates suppress failure)
q4_irreducible_human_activities: constitution ratification (adopting authority act — DM18: 0 ratification tokens in corpus); closure-clause adoption (3 DM17 clauses); definition of undefined authorities (24 A6 entities, DM9); adjudication of ambiguous predicates (2, DM6) and unresolved actors (DM4B); DM2 extraction review and server-side model identity attestation
q5_maturity: Experimental Platform
q6_sip_v2_minimum: corpus adapter abstraction: input reader + per-corpus lexicon/taxonomy config files, replacing embedded tables; parameterized DM15B/DM16/DM17: policy-unit anchor selectable per corpus instead of STEP-45 literals; DM18 subject enumeration derived from DM8/DM9 artifacts instead of authored lists; DM21 freeze asserts from manifest-generated values, not hard-coded corpus metrics; model identity provenance enforced from server response (memory fact: backend serves iq2_xs regardless of requested model); coverage warnings: empty/mis-classified inventory detection so vocabulary mismatch fails loudly
