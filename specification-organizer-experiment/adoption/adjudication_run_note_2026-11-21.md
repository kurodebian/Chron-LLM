# Adjudication run note 2026-11-21 — P2-EXT model identity (option B)

ADJUDICATED BY: user (2026-11-21), verbatim:
"A から B に変更します。実働エンジン（iq2_xs）への切替を明示的に裁定し、
サーバー応答側のモデル識別子もログに記録する方針で、残り 12 units
（mdsu0201, 0205, 0216, 0217, 0219-0226）を進めてください。"

DECISION:
- P2-EXT continuation runs use the actually-serving engine
  qwen3.8-flash-next-iq2_xs (server-reported at 10.0.0.1:8080), replacing the
  contract model qwen3.8-flash-next-gyro-gyro-s for this window only.
  The engine switch is an explicit deviation from tools/env_p2.sh, recorded
  here; env_p2.sh itself is not rewritten.
- Per-attempt provenance must record the server-reported model identifier:
  client metadata gains `model_reported` (response field). `model` stays the
  requested config value. Identity claims derive from model_reported.
- Scope: 12 units with no record: mdsu0201, 0205, 0216, 0217,
  0219, 0220, 0221, 0222, 0223, 0224, 0225, 0226.

PRESERVED (not re-adjudicated):
- 2026-11-21 FAIL entries (11, transport_error 503 engine exit -15): remain as
  recorded; prior-attempt identity claims stay unattributable.
- mdsu0218 OK entry (17:10Z): stays flagged engine-identity-unproven; record
  itself passes validator authority; no retroactive credit or removal.
- Unlogged interruption mdsu0221 attempt-1: remains a provenance gap; new
  attempts under this adjudication are logged normally.
- 2026-11-11 unconfirmed model field claims remain unconfirmed; this note does
  not confirm them.
- P0/P1 freeze layers, adoption records, immutable claim layers: untouched.

RUN (under this adjudication): background runner, env override
MDSHEETS_DM2_MODEL=qwen3.8-flash-next-iq2_xs, existing 87 records skipped via
resume; append-only log. Post-run: verifier honest-display recompute (99/99
expected only if all complete; else partial display, no fabricated digest).
