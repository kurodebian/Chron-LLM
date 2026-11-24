# 状態ノート 2026-11-21 (session continuation, P2-EXT)

ASOF: 2026-11-21 (Asia/Tokyo)。2026-11-11 状態ノートの続き(トラック: mdsheets DM-2 extension)。

## 現在の状態(検証済み)
- results/mdsheets-dm2-ext/: 87/99 record files (extraction_log OK entries 87 unit,
  per-attempt validation authority OK at attempt time)。
- 12 units records missing: mdsu0201, 0205, 0216, 0217, 0219-0226。
- mdsheets_dm2_verify.py --results results/mdsheets-dm2-ext (再実行 2026-11-21):
  units_checked 99 / records_ok 87 / failures 24 (12 unit × log_ok_count + record_missing) /
  verdict FAIL (正直な欠落表示、未完成のため results_digest 未記録)。
- P1 corpus verify 再実行: 127/127 records PASS (byte-identical 確認)。

## このセッションで追加された証跡(append-only log、変更なし)
- FAIL entries 11 (2026-11-21T15:39Z..18:03Z): mdsu0201×2, 0205×2, 0216×2, 0217×2,
  0219×2, 0220×2 — transport_error HTTP 503 "the engine stopped unexpectedly
  (exit code -15); the next request restarts it"。
- OK entry 1: mdsu0218 (17:10:45Z, STEP-211.dm2.json, validator OK)。
- 中断: mdsu0221 attempt-1 は ~18:03Z 開始、ハング後 ~21:05Z に kill (exit -15)。
  log entry 無し = provenance gap (unlogged interruption)。MISSING_EVIDENCE != PASS。
- 2026-11-21 の dry-run で report.json 再生成(13 units planned, skipped_resume 86)。
  report.json の run.ok/fail は 0(この run の実行分は log にのみ)。

## 対立(逐語保存、裁定待ち)
1. Contract note invariant: "P1 results_digest_p2 must stay
   32d4f9a838495981176c043d566505314f657757e3e8324921c927660c87976e"
   (notes/mdsheets-dm2-extension.md L14, commit f5836fa で導入)。
   現物照合: 同方法(verify authority、メソッド f5836fa 以降不変)+ committed P1 records
   (acc4301 以降一切変更なし、working tree clean)で再計算 = d6e2445365e49d1d…
   6つの自然な計算 variant (trailing newline, sha-only, unsorted, concat) でも 32d4f9a8
   は再現されず。P1 record・report・log に当該 digest の記録無し(全 repo検索 1 hit =
   note 自身の claim)。→ note claim は artifact から検証不可能。保存、修復しない。

## ブロッカー(実行停止、裁定待ち)
- P2 contract model: qwen3.8-flash-next-gyro-gyro-s。10.0.0.1:8080 で engine load が
  毎リクエスト exit -15 でクラッシュ(2026-11-21 全 11 FAIL attempt)。
- 同一 endpoint が現在 qwen3.8-flash-next-iq2_xs engine で応答(モデル名を何 requests
  しても model field = iq2_xs。~16:4xZ probe で確認)。当該 endpoint は Hermes agent
  session 自身の inference backend と同一 (.hermes/.env の HERMES_CUSTOM_10_0_0_1_8080)。
  → gyro-gyro-s engine は server から除去/退避済み。server 側修復は agent 制御外。
- Model identity provenance 問題: runner log の client.model は client config 値。server
  response の model field は log されない。この状態で re-run すると log に gyro-gyro-s
  と記録されるが生成 engine は iq2_xs = claim 不一致。実行していない。
  mdsu0218 (17:10Z OK) も同一 endpoint のこの window 内で生成 — engine identity は
  artifact から証明不可能(config claim gyro-gyro-s、response model field 記録無し)。
  record 自体は validator authority OK、verify check 通過 — identity 問題は裁定事項として保存。
- 裁定オプション(未実行、user adjudication 待ち):
  A. server 側で gyro engine 復帰 → contract model で 12 units re-run (clean)
  B. switch 裁定: client に server-reported model field 記録を追加 + deviation note
     + loaded engine (iq2_xs) で 12 units 実行 (~12.3k chars 残、small batch)
  C. 12 units 未実施のまま block note + verify FAIL 状態保存、STOP
  D. backend を agent session 用に維持、P2-EXT track 全面 pause

## 不変確認(このセッション)
- P0/P1 freeze layers, adoption records, immutable claim layers: 触れていない。
- Corpus md_sheets: verify の corpus digest drift check pass (P1 run)。
- Organizer suite: 324 passed (2026-11-21 再実行)。
- chron-llm-causal suite: 195 passed + 1 skipped (2026-11-21 再実行、cwd=chron-llm-causal)。
  cwd=repo root 実行では DATA_DIR cwd 依存で 37 failed + 26 errors (cwd artifact、
  suite 損傷ではない; 2026-11-11 claim 188+1 は test 追加により 195+1 へ更新)。

規律: VERIFICATION_IS_NOT_AUTHORIZATION / ARTIFACT_EXISTENCE != NORMATIVE_ADOPTION /
MISSING_EVIDENCE != PASS / MUTATIONS on immutable layers = 0 / STOP=TRUE (裁定まで)。

---

## 2026-11-22 adjudicated run (option B)

EXECUTED under adoption/adjudication_run_note_2026-11-21.md (option B): 12 planned units,
engine qwen3.8-flash-next-iq2_xs via env override, model_reported logging active
(client + log-entry client block; suite 324 passed after patch).

OUTCOME (append-only log, 24 entries 01:49Z-05:33Z):
- OK 3: mdsu0220 attempt2, mdsu0221 attempt2, mdsu0226 attempt2 — all
  model_reported == qwen3.8-flash-next-iq2_xs, finish=stop (identity consistent 3/3).
- FAIL 21 (all transport; engine instability persists under adjudicated engine:
  HTTP 503 engine stopped exit -15 / read timeouts). Units exhausted max_attempts=2:
  mdsu0201, 0205, 0216, 0217, 0219, 0222, 0223, 0224, 0225 (9 units, no records).
- FAIL entries have model_reported=null (no response existed) — not identity mismatch.

VERIFIER honest display (2026-11-22, ext ledger invoke): units_checked 99 / records_ok 90 /
failures 18 / verdict FAIL. Partial-set display digest 38151b074c79b0a2a43ef3321edca83188d2dfa2ac8321f8a2577b280320ea51
— NOT recorded as completion digest (completion requires 99/99). No commit.

CARRIED (unchanged): 11 FAIL entries 2026-11-21, mdsu0218 identity-unproven flag,
unlogged interruption mdsu0221 attempt-1 (2026-11-21), 32d4f9a8 invariant contradiction,
P0/P1 layers untouched, 127/127 byte-identical.

OPEN DECISION (STOP until adjudicated): retry policy for the 9 transport-FAIL units
(max_attempts=2 is the standing run policy; raising it or waiting for server-side engine
recovery requires adjudication). Insurance cronjob eeb818532425 remains paused.
