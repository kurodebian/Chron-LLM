# Chron-LLM Specification Intelligence Platform v1 (frozen)

Formal analysis pipeline: DM2..DM20, five stages, reproducible from disk.

```
Natural Language Corpus (STEP-1..STEP-218)
  Stage A  Corpus -> Semantic Records   DM1 canonicalization -> DM2 semantic extraction
  Stage B  Semantic -> Facts            DM3 atomic fact extraction
  Stage C  Facts -> Governance Structures DM4 DM4B DM4C DM5 DM6 DM7 DM8 DM9 DM10
  Stage D  Governance -> Constitution   DM11 DM12 DM13 DM14A DM15 DM15B DM16
  Stage E  Constitution -> Closure      DM17 DM18 DM19 DM20
```

## Stage A — Corpus -> Semantic Records
- DM1: canonicalization / unitization | tools: tools/a1_segment.py, tools/run_a1a_corpus.py, tools/mdsheets_unitize.py, tools/mdsheets_unitize_ext.py | artifact: ledger/units/mdsheets_units.json | units=127, ext_units=99, total_records=226
- DM2: semantic classification (kind/modality/scope) | tools: tools/mdsheets_dm2_runner.py, tools/mdsheets_dm2_client.py, tools/mdsheets_dm2_verify.py | artifact: results/mdsheets-dm2/ + results/mdsheets-dm2-ext/ | records=226

## Stage B — Semantic -> Facts
- DM3: atomic fact extraction (actor/subject/predicate/object) | tools: tools/dm3_extract.py | artifact: results/dm3/dm3_fact_inventory.json | facts=402, holds=12463, records_emitting_facts=138

## Stage C — Facts -> Governance Structures
- DM4: actor resolution | tools: tools/dm4_resolve.py | artifact: results/dm4/dm4_actor_resolution.json | resolved=5087, unresolved=7017
- DM4B: actor adjudication | tools: tools/dm4b_adjudicate.py | artifact: results/dm4/dm4_actor_adjudication.json | reviewed=4568, confirmed=373, rejected=0
- DM4C: invariant extraction | tools: tools/dm4c_invariants.py | artifact: results/dm4c/invariant_inventory.json | invariants=376
- DM5: kernel IR generation (SBCL-verified) | tools: tools/dm5_kernel_ir.py | artifact: results/dm5/kernel_ir_manifest.json | ir_nodes=80, sbcl_validation={'parsed_forms': 80, 'kinds_ok': True, 'provenance_ok': True, 'raw': 'This is SBCL 2.2.9.debian, an implementation of ANSI Common Lisp.\nMore information about SBCL is available at <http://www.sbcl.org/>.\n\nSBCL is free software, provided as is, with absolutely no warranty.\nIt is mostly in the public domain; some portions are provided under\nBSD-style licenses.  See the CREDITS and COPYING files in the\ndistribution for more information.\nPARSED-FORMS: 80\nKINDS-OK: T\nPROVENANCE-OK: T'}
- DM6: predicate adjudication | tools: tools/dm6_predicates.py | artifact: results/dm6/predicate_inventory.json | unique_predicates=3, explicit_nodes=66
- DM7: state vocabulary discovery | tools: tools/dm7_states.py | artifact: results/dm7/kernel_state_inventory.json | candidates=31
- DM8: ontology construction | tools: tools/dm8_ontology.py | artifact: results/dm8/kernel_ontology.json | entities=231
- DM9: authority model construction | tools: tools/dm9_authority.py | artifact: results/dm9/authority_model.json | authority_entities=35
- DM10: verified state model | tools: tools/dm10_state_model.py | artifact: results/dm10/kernel_state_model.json | verified_states=16

## Stage D — Governance -> Constitution
- DM11: transition evidence inventory | tools: tools/dm11_transition_evidence.py | artifact: results/dm11/transition_evidence_inventory.json | evidence_entries=49, directed_edges=0
- DM12: constitution reconstruction | tools: tools/dm12_constitution.py | artifact: results/final/constitution_reconstruction.md + constitutional_principles.json | layers=18, principles=9, kernel_components=8
- DM13: constitutional gap analysis | tools: tools/dm13_gap_closure.py | artifact: results/final/constitutional_gap_closure.json | gaps=8
- DM14A: completeness criteria + scores | tools: tools/dm14a_completeness.py | artifact: results/final/constitution_completeness_report.md + closure_prerequisites.json + project_completion_scores.json | blocking_gaps=4, specification_intelligence_percent=62.0, constitution_percent=62.5
- DM15: governance policy recovery (search) | tools: tools/dm15_policy_recovery.py | artifact: results/final/governance_policy_references.json | governance_policy_references=4, policy_infrastructure_headings=63
- DM15B: STEP-45 equivalence validation | tools: tools/dm15b_equivalence.py | artifact: results/final/governance_policy_equivalence.json | verdict=PARTIAL_EQUIVALENT
- DM16: closure adjudication | tools: tools/dm16_step45_completeness.py | artifact: results/final/step45_completeness_adjudication.json | unresolved_items_45_14=15, unaccepted_status_fields_45_15=7, closure_sequence_minimal=4, can_be_ratified_today=False

## Stage E — Constitution -> Closure
- DM17: closure draft synthesis (3 normative clauses) | tools: tools/dm17_closure_draft.py | artifact: results/final/governance_policy_v1_draft.md + governance_policy_traceability.json | clauses=3, evidence_citations=27, new_concept_tokens=0
- DM18: ratification analysis | tools: tools/dm18_ratification_analysis.py | artifact: results/final/ratification_matrix.json + constitutional_authority_chain.json | ratification_subjects=16, authority_status_counts={'DEFINED': 1, 'PARTIALLY_DEFINED': 11, 'UNDEFINED': 4}, ratification_tokens_in_corpus=0
- DM19: authority-of-authority adjudication | tools: tools/dm19_bootstrap_analysis.py | artifact: results/final/constitutional_bootstrap_analysis.json | classification=C_EXTERNAL_RESPONSIBILITY
- DM20: acceptance record | tools: tools/dm20_acceptance_record.py | artifact: results/final/constitution_acceptance_record.md | status={'constitution_v1': 'NOT RATIFIED', 'governance_policy_v1': 'DRAFT (adoption CONDITIONAL)', 'completeness_justified_percent': 62.5}

## Pipeline contract
- Evidence-only: every output entry cites corpus evidence; adjudication never fills gaps.
- No inference of cause, loss, authority, or transitions; contradictions preserved verbatim.
- Every stage artifact records forbidden_constraints_honored where the task defined forbidden constraints.
- Deterministic re-execution: downstream stages read only on-disk prior artifacts; verbatim citations are re-audited against md_sheets at generation time.
- The pipeline records constitutional status; it never performs adoption or ratification (DM20 status: Constitution NOT RATIFIED).
- Corpus-specific parts are DM1 unitization and DM2 backend runner only; stages DM3..DM20 are corpus-agnostic over the DM2 record schema.

## Reproduction (from repo root, deterministic)
python3 tools/mdsheets_unitize.py; python3 tools/mdsheets_unitize_ext.py
python3 tools/mdsheets_dm2_runner.py   (LLM backend; verify via tools/mdsheets_dm2_verify.py)
then: dm3_extract, dm4_resolve, dm4b_adjudicate, dm4c_invariants, dm5_kernel_ir, dm6_predicates,
dm7_states, dm8_ontology, dm9_authority, dm10_state_model, dm11_transition_evidence,
dm12_constitution, dm13_gap_closure, dm14a_completeness, dm15_policy_recovery, dm15b_equivalence,
dm16_step45_completeness, dm17_closure_draft, dm18_ratification_analysis, dm19_bootstrap_analysis, dm20_acceptance_record

## Portability (STEP-219+ / new corpora)
Only Stage A is corpus-specific (unitizer + DM2 backend). Stages B..E consume the DM2 record schema
unchanged; constitutional phases (D, E) apply the same REQUIRED/DEFERRED ledger and evidence-only rules.

## Freeze status
- Version: v1, frozen 2026-11-24T14:33:06.933502+00:00
- Stage tools hashed: 28; artifacts hashed: 55 (manifest JSON holds sha256 for each)
- Recorded constitutional status at freeze: Constitution v1.0 NOT RATIFIED; Governance Policy v1.0 DRAFT (adoption CONDITIONAL); completeness 62.5% justified.