# DM11 Transition Evidence Report

Date: 2026-11-24

## Metrics
| metric | value |
|---|---|
| collected_evidence_entries | 49 |
| classification_counts | {"T1 ExplicitTransition": 10, "T5 NonTransition": 19, "T2 LifecycleReference": 11, "T4 GateReference": 6, "T3 StatusReference": 3} |
| dm3_fact_hits | 49 |
| dm4c_invariant_hits | 46 |
| dm5_node_hits | 16 |
| concrete_endpoint_pairs_named | 1 |
| termination | all dm3 facts + dm4c assertions + dm5 node assertions + dm10 entry/exit statements scanned; dedup by normalized phrase equality |

## T1 ExplicitTransition

| evidence_id | phrase (truncated) | state linkage | sources |
|---|---|---|---|
| E-001 | * `REVOKED`: 権限ある主体による失効が正式に記録された状態 | REVOKED | DM3-00306, DM4C-00012 |
| E-002 | * `REVOKED`: 権限を持つ主体が明示的に取り消した状態 | REVOKED | DM3-00004, DM4C-00013 |
| E-006 | 3. ブレーカー解除の許可主体は、解除の外部効果を検証済みと宣言する権限を自動的には持たない | — | DM3-00200, DM4C-00060 |
| E-020 | | `REVOKED` | 権限ある主体が有効性を取り消した | 過去の履歴消去 | | REVOKED | DM3-00126, DM4C-00177 |
| E-021 | | `REVOKED` | 権限を持つ失効主体の判断により、対象となる受理・信頼・認可の効力を取り消した状態 | REVOKED | DM3-00156, DM4C-00178 |
| E-034 | 実行主体が「解除した」と報告したことだけで `RESET_EFFECT_VERIFIED` にしてはならない | RESET_EFFECT_VERIFIED, 実行主体 | DM3-00201, DM4C-00321, DM4C-00321 |
| E-037 | 復旧によって新しいワーカーを割り当てても、旧ワーカーが停止したとは限らない。したがって、ワーカーのプロセス停止を安全性の唯一の根拠にしてはならない | ワーカー | DM3-00361, DM4C-00328, DM4C-00328 |
| E-042 | 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける | 実行主体 | DM3-00032, DM4C-00349 |
| E-043 | 状態遷移には、遷移元・遷移先・実行主体・判定根拠・証拠参照・対象バージョンを記録する。状態の変更だけで過去の監査記録を上書きしてはならない | 実行主体 | DM3-00401, DM4C-00350, DM4C-00350 |
| E-049 | 隔離解除には、明示的な解除条件、検証証拠、裁定主体、対象範囲、使用した Profile Version を必要とする | — | DM3-00343, DM4C-00375 |

## T4 GateReference

| evidence_id | phrase (truncated) | sources |
|---|---|---|
| E-008 | 6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる | DM3-00187, DM4C-00068, DM4C-00068, DM10-008 |
| E-009 | 6. `PASS_WITH_CONDITIONS` には条件、期限、責任主体、解除条件、再評価トリガーを必須とする | DM3-00286, DM4C-00069 |
| E-013 | PASS の宣言には、対象 Scope、Baseline、Window、Policy Version、評価時点、Evidence Manifest、判定主体を付ける。未実行試験、欠測データ、未解決の矛盾を PASS の根拠にしてはならない | DM3-00243, DM4C-00116, DM4C-00116, DM10-012 |
| E-014 | PASS の宣言には、対象バージョン、評価時点、実行証拠、判定主体を記録する。試験未実行、外部効果未確認、未解決競合を PASS の根拠にしてはならない | DM3-00239, DM4C-00117, DM4C-00117, DM10-012 |
| E-031 | 単一障害点の存在を検出した場合、その存在だけを理由にシステム全体を不適合と断定する必要はない。ただし、その障害点が失われた際の検出能力、影響範囲、Fail-Safe動作、復旧可能性を明示しなければならない | DM3-00263, DM4C-00306, DM4C-00306 |
| E-033 | 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験 | DM3-00055, DM4C-00320, DM4C-00320 |

## T2 LifecycleReference

| evidence_id | phrase (truncated) | sources |
|---|---|---|
| E-004 | * ORPHANED AUTHORIZATION: 有効な根拠、対象、発行主体、権限範囲またはライフサイクル接続を確認できない認可記録 | DM3-00281, DM4C-00029 |
| E-011 | ADL-OPEN-02  状態遷移を許可する権限主体 | DM3-00101, DM4C-00090 |
| E-019 | | `CCI-OPEN-11` | Quarantine の権限 | 隔離・解除の決定主体、証拠、監査要件 | DM3-00226, DM4C-00146 |
| E-024 | | PSM-OPEN-13 | 縮退解除の承認主体と必要な独立性 | | DM3-00108, DM4C-00262 |
| E-025 | | Trust / Key Lifecycle | 署名・主体・権限・取消しの検証 | `NOT_VERIFIED` | | DM3-00358, DM4C-00270 |
| E-039 | 未解決：実際の主体・権限モデル、承認者の信頼根拠、ポリシー失効・再評価規則、トランザクション状態機械との統合、監査証跡の永続化契約 | DM3-00056, DM4C-00336 |
| E-041 | 次STEPでは、STEP-168の修正ライフサイクルから生成される証拠を対象に、証拠連鎖の完全性、実行主体の証明、結果の真正性、監査履歴の保存、Canonical Commit適格性の判定を規定する | DM3-00300 |
| E-045 | 自動 Safe-State 遷移を許容する場合、対象トリガー、許可操作、優先順位、認可主体、競合処理、失敗時の扱いが事前に定義されていなければならない | DM3-00240, DM4C-00360 |
| E-046 | 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う | DM3-00026, DM4C-00370 |
| E-047 | 部分起動は、未検証のシステムを通常運転として扱うための例外ではない。公開される能力、禁止される操作、状態遷移、監査要件を別途定義する必要がある | DM3-00059, DM4C-00372, DM4C-00372 |
| E-048 | 重大度の語彙、異常の解除条件、判定権限は別の規範定義が必要であり、上記の `UNASSESSED` 等を既存システムの実在状態とみなしてはならない | DM3-00287, DM4C-00373, DM4C-00373, DM10-016, DM10-016 |

## T3 / T5

| evidence_id | class | phrase (truncated) |
|---|---|---|
| E-003 | T5 NonTransition | * Acceptance の裁定者が実際に適切な判断をしたこと |
| E-005 | T5 NonTransition | 2. ブレーカーの実行制御主体は、ポリシーに明示されない限り、解除承認を自己付与してはならない |
| E-007 | T5 NonTransition | 4. 解除権限を持つ主体と適用ポリシーが明示されていること |
| E-010 | T5 NonTransition | `COMPLETE_WITH_LIMITATIONS` を利用できるのは、承認済み契約が限定完了を明示的に許容し、その範囲・条件・責任主体・残留リスクを検証可能にしている場合に限る |
| E-012 | T5 NonTransition | OI-174-06: 停止要求の優先順位が競合した場合の裁定主体 |
| E-015 | T5 NonTransition | Residual Risk Acceptance — 復旧後に残存するリスクが明示され、権限を持つ主体によって受容または拒否されたか |
| E-016 | T5 NonTransition | Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する |
| E-017 | T5 NonTransition | STEP-134 は、個々の復旧ループが閉鎖された後にも残り得る未解決障害、未確認の外部効果、保留操作、証拠不足、依存先の不整合、再発可能性を、システム全体の残留リスクとして追跡するための契約を定義する |
| E-018 | T3 StatusReference | STEP-84 が決定するのは、依存関係変更に対して必要な制御要求と、その根拠・優先順位・期限である。次工程では、これらの要求を実際の制御主体へ配送し、適用・失敗・部分完了・結果不明を検証可能な状態として管理する契約を定 |
| E-022 | T3 StatusReference | | Kernel | Canonical Commit の唯一の権限主体 | 未承認の状態変更 | |
| E-023 | T5 NonTransition | | OI-204-13 | テスト実行主体と検証主体の分離 | 実際の権限・アクセス制御 | |
| E-026 | T5 NonTransition | これらの役割を同一主体が兼任できるかは、既存規範と承認済み権限ポリシーに従って判定する。規則が存在しない場合、STEP-99 が独自に兼任を許可または禁止したことにしてはならず、`AUTHORITY_RULE_UNRES |
| E-027 | T5 NonTransition | ただし、実行時刻、試験実行 ID、生成主体、証拠取得時刻など、実行ごとに変化するメタデータまで同一である必要はない。決定性の比較対象と除外対象は、試験開始前に定義しなければならない |
| E-028 | T5 NonTransition | イベント生成主体が `EVENT_EMITTED` と報告した場合も、独立した受信証拠がなければ、収集側にイベントが到達したことを確定してはならない |
| E-029 | T5 NonTransition | リスク評価を行う主体、受容を承認する主体、実際の再開を許可する主体は、論理上区別する |
| E-030 | T5 NonTransition | 単一 Writer を論理的に宣言するだけでは十分ではない。旧 Writer が実際に Commit を行えないことを、システムの権限境界で強制しなければならない |
| E-032 | T5 NonTransition | 変更時には、旧版と新版のダイジェスト、変更理由、承認主体、影響対象、実行中ステージ、未完了操作、証明書・認可への影響、再評価結果を記録する |
| E-035 | T5 NonTransition | 実際の主体・権限名は実装上の Registry で確定する。上表は責務境界の提案であり、現行実装の存在を意味しない |
| E-036 | T5 NonTransition | 実際の権限主体、委任規則、署名要件は別途確定が必要である。上表は責務の論理的分離を定義するもので、既存システムに当該ロールが実装されていることを示さない |
| E-038 | T5 NonTransition | 有限グラフ上の単純な経路探索だけでは、運用上の到達可能性を確定できない場合がある。ガードが時間、外部システム、可変ポリシー、資源競合、権限の有効期間に依存する場合、その制約を評価しない限り `OPERATIONALLY_ |
| E-040 | T3 StatusReference | 本契約では、`SPLIT_BRAIN` を、排他的な権限スコープにおいて、相互に両立しない複数の主体が同時に有効な権限を行使できる状態、またはその状態が発生したと判断するための証拠が存在する状態として扱う候補を提案する |
| E-044 | T5 NonTransition | 耐久性保証は、実際のストレージ・ファイルシステム・同期 API・ハードウェア構成の保証に基づいて定義する。これらの保証が未確認の場合、`DURABLE` を宣言してはならない |

## Evidence quality

- T1 entries assert transition SCHEMA and governance (遷移元/遷移先 fields, revocation exit rows, RESET become-prohibition, quarantine lift conditions), not directed X->Y edges.
- Concrete endpoint pairs named between known state tokens: 1. No phrase states 'from STATE-A to STATE-B'. The sole co-occurrence sits inside a become-prohibition sentence, not a directed transition. Co-occurrence detail: E-034 tokens ['RESET_EFFECT_VERIFIED', '実行主体'] — token co-occurrence inside one sentence; not a directed from->to transition statement.
- T1 includes become-prohibition sentences (実行主体報告だけで RESET_EFFECT_VERIFIED にしてはならない; ワーカー停止を唯一の根拠にしてはならない) and exit-condition requirements (隔離解除には明示的な解除条件…必要).
- Pending-definition markers demote governance rows to T2 (各遷移承認主体 -> 別途採用された Governance Policy, ADL-OPEN-02, Safe-State 事前定義, UNASSESSED 別の規範定義).
- Exit vocabulary without state anchor (ブレーカー解除 rows) stays T5: exit governance names no state.

## State machine extraction

NOT possible. Explicit transition semantics exist (T1/T4 above) but the specification names no directed edges between DM10 verified states; entry conditions (6) and exit conditions (2) are constraints, not transitions; lifecycle governance is deferred to separate policy definitions (T2). A state machine would require inventing edges, which DO_NOT forbids.
