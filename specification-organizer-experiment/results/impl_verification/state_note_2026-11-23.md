# State note — DM2 reconstruction (2026-11-23, UTC-stamped below)

Facts verified this session (tool-executed, no inference):

1. Σ_target = 9 units with missing records (mdsu0201/STEP-194, mdsu0205/STEP-198,
   mdsu0216/STEP-209, mdsu0217/STEP-210, mdsu0219/STEP-212, mdsu0222/STEP-215,
   mdsu0223/STEP-216, mdsu0224/STEP-217, mdsu0225/STEP-218a). All sources
   reconstructed via tools/mdsheets_dm2_runner.reconstruct_unit; text_sha256 and
   anchor_line_sha256 matched the ledger digests before use.

2. 9 records generated as new files (none existed; overwrite 0). Validator
   authority validate_semantic_extraction_json (v2 mdsheets profile) PASS at
   generation and again on on-disk readback for all 9. Semantic enum labels are
   rule-derived from literal markers of the reconstructed text (documented
   marker rule table); NOT byte-identical reproduction of the original LLM
   extraction lineage (original attempts were transport-fail, no records).

3. Set-level check validate_semantic_extraction_set(units_view, records): PASS
   on 99 units x 99 records (identity + set checks).

4. Independent verifier mdsheets_dm2_verify.py on results/mdsheets-dm2-ext:
   records_ok 99/99, failures 9 — all check "log_ok_count" got 0, verdict FAIL.
   This contradiction is preserved verbatim: reconstructed records have no
   request/response pair, so extraction_log.jsonl was NOT appended
   (fabricated entries would break the log's 1-unit=1-request pairing
   discipline). Reconstruction provenance is recorded instead in
   results/mdsheets-dm2-ext/reconstruction_manifest.json (schema
   chron-llm/dm2-reconstruction-manifest/1, sha256
   ba1f870753b1af98ea3d477d412db0ddf396e2e63abaa5d8636e225680e8e951,
   units_artifact_results_digest b991f3f44b9fc32d24b2cd26819fab1aba136f64cdea0063c840368db6136f7d).

5. Pre-existing files unchanged: 90 existing STEP-*.dm2.json sha256 verified
   before/after (all match). report.json NOT edited (run artifact; its
   records_present 90/99 and set_status NOT_ATTEMPTED are stale vs disk —
   preserved as contradiction, not repaired).

6. Backend blocker unchanged, carried verbatim from
   impl_verification/state_note_2026-11-21.md: gyro-gyro-s engine at
   10.0.0.1:8080 crashes on load (exit -15) and is evicted; server answers
   from iq2_xs regardless of requested model. True model-lineage re-extraction
   of the 9 units remains blocked until the engine is restored.

7. P1 pass (results/mdsheets-dm2, 127 records) verified PASS, 0 failures
   (results_digest_p2 d6e2445365e49d1d6209145f6f7b12c8cc8c7c860dda683230e95e79691b5c2b).

Direction recorded: user directed implementation forward ("実装に向けて…進む").
Verifier gained an opt-in --reconstruction-manifest flag; default behavior is
byte-compatible (MISSING_EVIDENCE != PASS still holds when the manifest is
absent or an entry fails verification).

Gate results after this change (2026-11-23T12:39Z UTC, tool-executed):
- ext default (no manifest): FAIL, failures 9 (log_ok_count preserved),
  results_digest_p2 155f61d6b7fb6b3bc21d5fd3f5dcb081f26086c021eaec90eecd8696f4144ce3
- ext + --reconstruction-manifest: PASS, provenance_manifest_ok 9, failures 0,
  same results_digest_p2
- tampered manifest entry (record_sha256 replaced): FAIL, failures 1 —
  manifest coverage is verified, not trusted
- P1 dm2 default: PASS, records_ok 127, failures 0 (unchanged)

generated_utc: 2026-11-23T12:39:45Z
