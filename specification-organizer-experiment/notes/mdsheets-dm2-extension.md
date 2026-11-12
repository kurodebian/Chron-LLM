# mdsheets DM-2 extension execution contract (P2 scope extension)

Scope decision: P2 pass extension over Freeze-02 extension units
(mdsu0128..mdsu0226, 99 units, schema
chron-llm-mdsheets-units-ext/v1, artifact id
mdsheets-units-ext-freeze-02-a), per ADR-006 (RATIFIED prerequisite:
CORPUS-FREEZE-MDSHEETS-02 recorded in ledger/freeze/mdsheets_freeze.json).

Isolation (ADR-006):
- input artifact:  ledger/units/mdsheets_units_ext.json (frozen; do not edit)
- output corpus:   results/mdsheets-dm2-ext/ (records named by unit step)
- P1 corpus results/mdsheets-dm2/ and artifact
  chron-organizer-dm2-mdsheets-a are untouched; P1 results_digest_p2
  must stay 32d4f9a838495981176c043d566505314f657757e3e8324921c927660c87976e
- freeze layer, adoption records, claim artifacts: do not edit

Gate policy for the extension set (derived deterministically from the
frozen units artifact, not copied from P1):
- min-size unit: STEP-161a (mdsu0166, 1042 chars)
- max-size unit: STEP-148 (mdsu0151, 66423 chars)
- P1 gate steps STEP-113 / STEP-120 remain P1-only (P1 set_status stays
  ATTEMPTED_AND_PASS via mdsheets_dm2_verify.py)

Run protocol:
  python tools/mdsheets_dm2_runner.py --units ledger/units/mdsheets_units_ext.json
CLI resumes across interruptions (OK = record file + validator-OK log
entry). FAILed units are retried by re-running; after 2 max_attempts
they are reported in report.json run.failures.

Completion contract:
- 99 record files in results/mdsheets-dm2-ext/, reconstruction_errors []
- gate all_required_pass true for derived policy steps
- results_digest_ext recorded via mdsheets_dm2_verify.py --units
  ledger/units/mdsheets_units_ext.json (schema chron-organizer-dm2-mdsheets-ext/v1)
- organizer suite PASS, chron-llm-causal suite PASS, worktree clean
