# DM3 Sub-unit Fact Extraction Report (2026-11-23)

Pipeline: tools/dm3_extract.py (deterministic, stdlib-only).
Inputs: the frozen DM2 baseline (226 records, aggregate digest
66f7722cb26d8e573bdbf1ee57d5244e6958542f29a1db2390c1dd48e6732220).
The extractor aborts if any record's disk sha256 differs from the baseline
digest inventory; it ran clean => DM2 and provenance were NOT modified.
No code generated, no causal graph generated.

## Method
Sentence-level extraction over each record's source_text slice. Absolute
line numbers computed as line_start + (slice-line − 1). Each sentence is
classified verbatim; facts copy evidence phrases byte-for-byte
(evidence_hash = sha256 of phrase).

Normative token vocabulary (verbatim corpus tokens; modality map applied):
- PROHIBITED: してはならない / MUST NOT / 禁止する / 禁止され / 禁止  (must not, prohibited)
- REQUIRED:   しなければならない / 必須とする / 必須である / MUST   (must, shall)
- OPTIONAL:   してもよい / may                                       (may)

Atomicity gates (NO_FACT_IF, enforced):
1. resolution.status == ambiguous OR semantic_kind == Unclassified -> record hold
2. sentence carries >1 normative token -> multiple_interpretations hold (no compound facts)
3. normative sentence without explicit actor term -> actor_absent hold
4. sentence without subject term (quoted 「」 term, Latin identifier, or
   katakana token) -> subject_absent hold
5. sentence without normative token -> predicate_absent (not held, except typed
   candidates below)

Typed candidates (candidate=true, never implementation-ready):
- DependencyFact: normative-free sentence with explicit Step/STEP-N reference
  + actor + subject. Reference existence only — no direction, no causal claim.
- AuthorizationFact: normative-free sentence with 権限/裁定/承認/許可 + actor
  + subject.
- DefinitionFact: kind==Definition record, sentence contains とは, actor+subject.
Precondition/Postcondition/Exception facts: 0 emitted — every qualifying
sentence failed the gates (all 例外 mentions are normative-free prose or
compound sentences; conditional clauses always bundle a prohibition token).

Confidence rules: normative facts high (model-lineage) / medium (reconstruction);
candidates medium (model-lineage) / low (reconstruction).

## Metrics (from dm3_fact_summary.json, measured)
- records_total / records_processed: 226 / 226 (TERMINATION satisfied)
- facts_total: 402 across 138 steps (facts_per_step in summary JSON)
- prohibition_count: 66 | requirement_count: 16 | constraint_count: 0
- invariant_count: 0 | definition_count: 2
- dependency_candidate_count: 24 | authorization_candidate_count: 294
- exception/precondition/postcondition_count: 0 / 0 / 0
- ambiguous_count: 12, unclassified_count: 12 — the SAME 12 records
  (STEP-24, 29, 63, 73, 92, 93, 95, 126, 131, 132, 165, 199 are both
  resolution_ambiguous and semantic_unclassified; held at record level)
- sentence holds: 12,463
  actor_absent 12,104 | subject_absent 192 | multiple_interpretations 167
- implementation_ready_count: 82 (non-candidate, confidence high,
  model-lineage provenance)
- provenance split: model-lineage 378 facts, reconstruction 24 facts
  (reconstruction-class steps STEP-194/198/209/210/212/215/216/217/218a;
  STEP-212 emitted no facts)
- modality split: PROHIBITED 66, REQUIRED 16, none 320 (candidates/definitions)
- scope split: system-wide 350, component-specific 42, global 10
- actor split: 主体 279, システム 60, 実行主体 33, 裁定者 12, ワーカー 7,
  検証者 7, 管理者 4

## Independent audit (separate pass, all green)
- evidence_hash == sha256(evidence_phrase): 402/402
- evidence_phrase verbatim substring of the cited corpus line: 402/402 facts,
  12,463/12,463 holds
- cited line within record line_start..line_end: 402/402
- atomicity re-check (exactly one normative token per emitted phrase): 0 violations
- duplicate fact ids: 0

## Known weaknesses (not repaired — held, not fabricated)
- AuthorizationFact candidates include table-row noun phrases (e.g.
  "| NAE-OPEN-12 | 外部システムへの採用効果の権限 | …") — authority inventory
  rows, not assertions; all flagged candidate=true, none implementation-ready.
- 3 candidates carry subject token "Step" (weak subject) — flagged.
- 12,104 actor_absent holds are mostly table rows and impersonal normative
  sentences; the dominant blocker for coverage is actor explicitness, not
  sentence detection.
- constraint_count/invariant_count 0: Constraint-kind records' normative
  sentences lacked explicit actors and were held; the 66 prohibition facts and
  16 requirement facts absorbed them under modality typing.
- Exception/Precondition/Postcondition classes are structurally absent from the
  corpus at sentence level — consistent with the DM3 feasibility report
  (Exception kind count 0).

## Outputs
results/dm3/dm3_fact_inventory.json   (402 facts + 12,463 holds + 12 record holds)
results/dm3/dm3_fact_summary.json     (metrics above)
tools/dm3_extract.py                  (extractor, reruns deterministically)
