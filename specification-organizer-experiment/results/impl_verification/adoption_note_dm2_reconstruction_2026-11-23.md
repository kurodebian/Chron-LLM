# Adoption Note — DM2 Reconstruction (2026-11-23)

TASK: DM2_RECONSTRUCTION_ADOPTION_AND_COMMIT
Adopted: 2026-11-23 (UTC-stamped below). All values tool-executed this session;
no inference, no repair, contradictions preserved verbatim.

## 1. Decision

Adoption conditions evaluated on measured values:
- records_present == units_total: DM2 127/127, DM2_EXT 99/99, TOTAL 226/226 — true
- validator_pass: true (all 226 records pass validator authority on disk)
- provenance_pass: true (90 model-lineage units via extraction_log pairing;
  9 reconstructed units via reconstruction_manifest digest verification)
- existing_records_modified == false: true (0 disk-vs-log sha mismatches on the
  90 model-lineage records; overwrite_existing = 0, 9 targets had no file)

ADOPTION: adopt_reconstruction_manifest = TRUE.

## 2. Evidence

F1 missing units (9): STEP-194, STEP-198, STEP-209, STEP-210, STEP-212,
STEP-215, STEP-216, STEP-217, STEP-218a (units mdsu0201, mdsu0205, mdsu0216,
mdsu0217, mdsu0219, mdsu0222, mdsu0223, mdsu0224, mdsu0225).
F2 all reconstructed via deterministic reconstruct_unit (sha-verified slice).
F3 validator_pass: set-level validate_semantic_extraction_set PASS on
99 units x 99 records; independent verifier records_ok 99/99.
F4 provenance_pass: default gate FAIL covers only the 9 units with 0 OK log
entries; with --reconstruction-manifest all 9 covered, failures 0.
F5 existing_records_modified=false: 90 OK-log records, disk sha256 == logged
record_sha256, mismatches 0.
F6 overwrite_existing=0: all 9 target files were absent before generation.
F7/F8 record_count=226, unit_count=226 (127+99), ledger->record mapping
unique, disk file set == ledger mapping in both dirs, cross-dir overlap 0,
duplicate records 0.
F9 tamper test (fresh run): one manifest entry's record_sha256 replaced ->
verdict FAIL, failures 1, provenance_manifest_ok 8, exit 1. Manifest coverage
is verified, not trusted.
F10 model_lineage_recreated=false: no model call; original generation for the
9 units never completed.
F11 extraction_log_modified=false: ext extraction_log.jsonl sha256
e7cb1b9a0e8257241cb3c1a44663794dcdf927818128482681e850f6741b4098, 142 entries,
mtime 2026-11-22T14:33:31 (before reconstruction mtimes 2026-11-23T18:07);
0 OK entries for the 9 reconstructed units. Nothing appended.
F12 root cause (verbatim from state_note_2026-11-21): transport_error_http503
+ engine_exit_minus15 + gyro_gyro_s_instability (engine at 10.0.0.1:8080
crashes on load, server answers from iq2_xs regardless of requested model).

Digests:
- reconstruction_manifest.json sha256 ba1f870753b1af98ea3d477d412db0ddf396e2e63abaa5d8636e225680e8e951
  (schema chron-llm/dm2-reconstruction-manifest/1, units_artifact_results_digest
  b991f3f44b9fc32d24b2cd26819fab1aba136f64cdea0063c840368db6136f7d)
- reconstructed record sha256: STEP-194 e2cc1fb0…, STEP-198 ec7d5ee9…,
  STEP-209 75a514e5…, STEP-210 0951bfd0…, STEP-212 0151e366…, STEP-215 f8396642…,
  STEP-216 17a93936…, STEP-217 f572e0f2…, STEP-218a cdb58ad4… (full values in
  manifest entries)

## 3. Contradictions (preserved verbatim, not repaired)

- results/mdsheets-dm2-ext/report.json (run artifact, NOT edited):
  .set_check.records_present = 90, .set_check.units_total = 99,
  .set_check.set_status = "NOT_ATTEMPTED (partial run)" — stale vs disk state
  (99 records, set-level PASS). report.json records the partial run as it was;
  adoption does not rewrite it.
- results/mdsheets-dm2/report.json: .set_check 127/127 PASS, status COMPLETED
  — consistent with disk.
- Gate divergence: default gate verdict FAIL (9 log_ok_count) vs manifest-mode
  PASS. Both preserved; the FAIL is the missing-evidence assertion, the PASS is
  manifest-verified coverage. MISSING_EVIDENCE != PASS still holds without a
  valid manifest.
- Backend model identity: server claims requested model but answers from
  iq2_xs (state_note_2026-11-21) — model identity provenance must come from
  server response, not client config; unchanged.

## 4. Provenance Model

Two provenance classes, kept distinct:
- model-lineage (90 ext units + 127 dm2 units): request/response pairing in
  extraction_log.jsonl (append-only), record_sha256 logged, disk bytes match.
- reconstruction (9 ext units): chain = ledger text_sha256 + anchor_line_sha256
  (digest-verified slice) -> documented literal-marker rule table ->
  validator authority (tools/validate_dm2.py, mdsheets profile) -> record
  written once -> manifest entry with record_sha256 + ledger digests ->
  verifier re-checks entry against ledger + disk bytes. No extraction_log
  entry exists for these units by design: fabricating a request/response pair
  would break the log's pairing discipline (R7, R8).

## 5. Verification Results (2026-11-23, tool-executed)

- DM2 default gate: PASS, records_ok 127, failures 0,
  results_digest_p2 d6e2445365e49d1d6209145f6f7b12c8cc8c7c860dda683230e95e79691b5c2b
- DM2_EXT default gate: FAIL, failures 9 (log_ok_count only), records_ok 99/99,
  results_digest_p2 155f61d6b7fb6b3bc21d5fd3f5dcb081f26086c021eaec90eecd8696f4144ce3
- DM2_EXT + manifest: PASS, provenance_manifest_ok 9, failures 0, same digest
- Tamper test: FAIL as expected (F9)
- Set-level validator: PASS 99x99 (ext), P1 unchanged
- duplicate_records == 0, cross-dir filename overlap == 0

## 6. Remaining Risks

- Semantic enum labels of the 9 reconstructed records are rule-derived from
  literal markers, not byte-identical reproductions of the never-completed
  original LLM lineage; downstream consumers must treat these 9 records as
  reconstruction-class, not model-class.
- Backend engine instability persists; true model-lineage re-extraction blocked
  until gyro-gyro-s loads without exit -15.
- report.json staleness (§3) may mislead consumers that read the run artifact
  instead of the gate.

## 7. Future Recovery Conditions

If/when the engine is restored (loads gyro-gyro-s, server response carries true
model identity):
1. re-extract the 9 units through the normal runner (request/response logged);
2. append OK entries to extraction_log.jsonl (append-only, no edit of existing
   entries);
3. overwrite is forbidden — supersede: new record lineage adopted via log
   pairing, manifest entries for those units marked superseded_by_log_entry in
   a new manifest revision;
4. re-run both gates; default gate should then PASS for ext without manifest.

## 8. Formal Adoption Statement

"DM2 reconstruction artifacts are adopted as
canonical coverage recovery artifacts for the
missing 9 units.

Model lineage remains unavailable.

Provenance is established through
ledger digest validation,
anchor digest validation,
record digest validation,
and validator verification.

Coverage is complete.

No extraction log entries were fabricated."

generated_utc: 2026-11-23T13:26:33Z (UTC, date -u measured this session)
