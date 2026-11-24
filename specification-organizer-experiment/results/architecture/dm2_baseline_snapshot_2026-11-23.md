# DM2 Baseline Snapshot — Freeze Record (2026-11-23)

Freeze verified this session by tool execution. DO_NOT constraints honored:
DM2 records regenerated 0, modified 0, provenance modified 0.

## Record counts (measured)
- results/mdsheets-dm2: 127 STEP-*.dm2.json == ledger mdsheets_units.json 127 units
- results/mdsheets-dm2-ext: 99 STEP-*.dm2.json == ledger mdsheets_units_ext.json 99 units
- TOTAL: 226 records == 226 units; records_present == units_total TRUE
- duplicate_records == 0 (no filename dup within dirs, 0 cross-dir overlap,
  ledger→record mapping unique in both dirs, disk set == ledger mapping)

## Validator status (measured)
- DM2 default gate: PASS (records_ok 127, failures 0)
- DM2_EXT: validator authority PASS on all 99 on-disk records
  (set-level validate_semantic_extraction_set PASS 99x99);
  default gate FAIL covers ONLY log provenance (9 log_ok_count),
  not validator rejection. Manifest-mode gate PASS.
- validator_status == PASS TRUE for both dirs under adopted provenance model.

## Schema version
- Record schema (external profile): schemas/dm2-semantic-extraction-record-v2.mdsheets.schema.json
  (JSON Schema draft, title dm2-semantic-extraction-record-v2, mdsheets profile).
  Records carry no embedded schema_version field; validation is profile-based.
- Required record fields: unit_id, line_start, line_end, source_text,
  semantic_kind, semantic_evidence{phrases,lines},
  semantic_attributes{modality, structural_form, semantic_strength, semantic_scope},
  resolution{status, reason, candidate_kinds}
- Enums: semantic_kind [Heading, Requirement, Constraint, Definition,
  Description, Procedure, State, Event, Exception, Unclassified]
- Ledger schemas: chron-llm/mdsheets-units/1, chron-llm/mdsheets-units-ext/1

## Provenance model (two classes)
- model-lineage (217 records): extraction_log.jsonl request/response pairing,
  exactly 1 OK entry per unit, record_sha256 logged == disk bytes.
- reconstruction (9 records): reconstruction_manifest.json digest chain
  (ledger text_sha256 + anchor_line_sha256 → sha-pinned slice → literal-marker
  rule table → validator authority → record_sha256), verifier-checked.

## Reconstruction adoption decision
ADOPTED (adoption_note_dm2_reconstruction_2026-11-23.md): all adoption
conditions measured true; tamper test FAIL-as-expected proves manifest entries
are verified, not trusted; no extraction log entries fabricated
(extraction_log sha e7cb1b9a…, 142 entries, untouched by reconstruction).

## Known limitations
- 12 records resolution.status = ambiguous; 12 records semantic_kind =
  Unclassified (overlap counted separately, not repaired).
- Unit granularity: records span whole step blocks (e.g. STEP-120 lines
  16710-18290 = 1581 lines); evidence phrases/lines may cover only block
  boundaries. Multiple normative facts per record possible.
- Kind distribution: Requirement 173, Constraint 12, Description 13,
  Procedure 9, Definition 6, State 1, Unclassified 12; Event 0, Exception 0,
  Heading 0.
- ext report.json set_check stale (90/99 NOT_ATTEMPTED) — run artifact,
  preserved; gate is authoritative.
- The 9 reconstruction-class records carry rule-derived semantic labels,
  not byte-identical original LLM lineage.

## Baseline digest inventory
Full 226-record digest inventory: dm2_baseline_digests_2026-11-23.json
(this directory). Key digests:
- aggregate 226-record digest (sha256 of sorted "filename\tsha" lines):
  66f7722cb26d8e573bdbf1ee57d5244e6958542f29a1db2390c1dd48e6732220
- gate results_digest_p2 DM2: d6e2445365e49d1d6209145f6f7b12c8cc8c7c860dda683230e95e79691b5c2b
- gate results_digest_p2 DM2_EXT: 155f61d6b7fb6b3bc21d5fd3f5dcb081f26086c021eaec90eecd8696f4144ce3
- extraction_log DM2 / DM2_EXT sha256: see inventory JSON
- ledger dm2 / ext sha256: see inventory JSON
- reconstruction_manifest.json sha256: ba1f870753b1af98ea3d477d412db0ddf396e2e63abaa5d8636e225680e8e951

FREEZE STATUS: FROZEN — any change to the 226 records or logs invalidates
the aggregate digest and requires re-verification before downstream use.
