# ADR-009(提案): 矛盾する終端記録では停止する

- **Status:** PROPOSED(未批准)
- **提案日:** 2026-12-29
- **起案:** Claude。修正方針は junu が選択。**方針の選択は批准ではない。**
- **関連:** ADR-001、ADR-004

## 決定案

同じ txid に、COMMITTED と ABORTED の両方が現れた場合、どちらが正しいかを推測せず、HALT する。

- 順序は問わない(ABORTED → COMMITTED、COMMITTED → ABORTED)。
- HALT は解除されるまで続き、以後のフレームを受け付けない。
- 矛盾を起こしたフレームは登録しない。
- 同じ終端記録の繰り返しは矛盾ではない(I4)。

## ADR-004 との関係

ADR-004 の優先規則は変えない。bridge を正規の実装として維持したまま、その挙動を改める提案である。批准までは、現在の bridge の挙動が正である。

## 現在の挙動

| 並び | bridge | wal.lisp |
|---|---|---|
| ABORTED → COMMITTED | 確定として受け入れる | 停止 |
| COMMITTED → ABORTED | 確定を維持し、ABORTED も記録する | 停止 |

`wal.lisp` は、この提案より先に停止へ変更されている(COMMITTED → ABORTED はコミット 299263a、ABORTED → COMMITTED は 1a51e32)。批准されるまで、この挙動は暫定である。

## 理由

- ADR-001 は、未確定の取引の結果を推測で決めることを禁じている。矛盾する終端記録から一方を選ぶことも、同じ推測である。
- 正しく動く Kernel は、この並びを作らない。現れた時点で、どこかに誤りがある。
- ABORTED → COMMITTED を受け入れると、中断した取引が後から Canonical に入る。

## 採らなかった案

- **現状維持(最初の COMMITTED が勝つ):** 仕様の変更は不要だが、中断した取引が確定になりうる。
- **最初の終端記録が勝つ:** 停止せずに済むが、不整合が表に出ない。

## 影響とリスク

- 矛盾が1件でもあると、その取引だけでなく復旧全体が止まる。解除の手順は ADR-011(提案)で定める。
- HALT 後も、`canonical_frames()` と `recover_canonical()` は、それまでに確定した内容を返す(I3 と同じ)。利用側は `halted` を確認する必要がある。
- HALT の状態は保存されない。bridge を再起動すると消えるので、「解除されるまで続く」は今の実装では同じプロセスの中でしか成り立たない。

## この提案で決めないこと

終端記録の後に、同じ内容の PREPARED が来た場合の扱い。現在の bridge は受け入れ、その txid は「確定」と「IN_DOUBT」の両方に入る。`wal.lisp` は停止する。この食い違いは、批准しても残る。

## 根拠

- `wal_triad_bridge.py:203-217`(変更前。終端記録の処理)
- `runtime/phase-d/wal.lisp:242-251`(`check-transition`)
- `chron-llm-causal/tests/test_resolution_finality.py`

## 検証結果(2026-12-29、基準コミット 1a51e32)

- `chron-llm-causal/tests`: 変更前 194 合格・1 失敗、変更後 200 合格・1 失敗。増えた 6 件は本提案のテスト。
- 失敗の 1 件は変更前後で同じ(`test_phase7a_phase6_extraction_audit.py::test_provenance_and_path_resolution`)。
- `tests/test_cae_e2e.py`: 変更前後とも 5 合格。

- 上記の失敗 1 件は `/tmp` の作業ツリーでだけ起きた。本来の作業ツリーでは、変更後の全件が合格した。

検証の合格は、批准を意味しない。

## 批准後の作業

1. bridge の変更を取り込む。
2. 14 の「提案中」の表記を外す。
3. 批准記録を `adoption_records.json` に追加する。

否決した場合は、`wal.lisp`、そのテスト、14 を bridge の現在の挙動に戻す。
