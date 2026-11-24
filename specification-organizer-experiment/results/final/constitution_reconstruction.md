# DM12 — Constitution Reconstruction (STEP-1..STEP-218)

Reconstruction from verified artifacts DM2–DM11 + final adjudication docs. No code, no workflows, no state machines, no transitions, no invented semantics. Every cited phrase is verbatim (audit: 0 violations).

## PART 1 — Constitutional layers (18)

### Canonical History — 19 artifact hits ({"DM3": 9, "DM4C": 7, "DM5": 2, "DM11": 1})
- [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM3 DM3-00032] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM3 DM3-00118] | DMS-OPEN-16 | 競合する正準履歴を裁定する主体と証拠基準は何か
- corpus counts (system_type_adjudication.md): {"Canonical History": 1706, "source": "system_type_adjudication.md measured counts"}

### Commit Authority — 8 artifact hits ({"DM3": 4, "DM4C": 3, "DM5": 1})
- [DM3 DM3-00060] * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない
- [DM3 DM3-00178] | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- [DM3 DM3-00188] | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体

### Authority — 506 artifact hits ({"DM3": 230, "DM4C": 222, "DM5": 23, "DM10": 7, "DM11": 24})
- [DM3 DM3-00002] | NAE-OPEN-12 | 外部システムへの採用効果の権限 | 外部連携・照合契約 |
- [DM3 DM3-00003] | NAE-OPEN-19 | Adoption と Freeze の独立した承認主体 | Authority Separation Policy |
- [DM3 DM3-00004] * `REVOKED`: 権限を持つ主体が明示的に取り消した状態

### Validation — 136 artifact hits ({"DM3": 61, "DM4C": 56, "DM5": 9, "DM10": 2, "DM11": 8})
- [DM3 DM3-00013] | NFA-INV-02 | 裁定主体の権限を検証できなければ確定裁定としない
- [DM3 DM3-00017] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM3 DM3-00020] | AOI-OPEN-18 | Schema と Validator の規則競合の裁定主体 | Normative Authority Contract |

### Evidence — 108 artifact hits ({"DM3": 46, "DM4C": 37, "DM5": 13, "DM10": 1, "DM11": 11})
- [DM3 DM3-00017] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM3 DM3-00032] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM3 DM3-00037] 各成果物は、対象スコープ、入力スナップショット、規則版、証拠、生成主体、実行状態、内容ダイジェストに束縛する。成果物名を採用したことだけで、実ファイルやスキーマが存在するとみなしてはならない

### Acceptance — 37 artifact hits ({"DM3": 17, "DM4C": 14, "DM5": 2, "DM10": 1, "DM11": 3})
- [DM3 DM3-00055] 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験
- [DM3 DM3-00074] * `ACCEPTED_FOR_SCOPE` — 権限を持つ受入主体が、指定 Scope と制約の範囲で受け入れた
- [DM3 DM3-00085] Acceptance を決定する主体は、当該 Acceptance に必要な権限を有していなければならない

### Certification — 51 artifact hits ({"DM3": 23, "DM4C": 22, "DM5": 3, "DM10": 1, "DM11": 2})
- [DM3 DM3-00017] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM3 DM3-00024] Digest は改変検出の一要素であり、作成主体の真正性、承認権限、実行の実在性、意味的正しさを単独で証明しない。真正性が要求される場合は、既存の署名・鍵管理・権限検証契約に接続する
- [DM3 DM3-00031] | Coverage Certificate | 指定された Claim と Policy Evaluation に基づき、権限ある主体が特定の範囲について認証したことを表す記録

### Governance — 30 artifact hits ({"DM3": 12, "DM4C": 11, "DM5": 2, "DM10": 2, "DM11": 3})
- [DM3 DM3-00009] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- [DM3 DM3-00017] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM3 DM3-00026] 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う

### Adjudication — 101 artifact hits ({"DM3": 50, "DM4C": 47, "DM5": 1, "DM11": 3})
- [DM3 DM3-00009] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- [DM3 DM3-00011] * `REJECT` の裁定が権限ある主体によって行われている
- [DM3 DM3-00012] | NFA-T-02 | 裁定者の権限不明 | 裁定を確定しない |

### Prohibition/Guard — 220 artifact hits ({"DM3": 66, "DM4C": 66, "DM5": 66, "DM10": 10, "DM11": 12})
- [DM3 DM3-00006] 職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。具体的な分離要件が未確定の場合は、既存の権限・セキュリティ契約との整合を確認する
- [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM3 DM3-00036] 受理状態の更新に Canonical Commit が必要な場合、権限ある主体が Commit Protocol を通じて実施する。ローカルの受理キャッシュだけを変更して、正規の受理状態も変更されたとみなしてはならない

### Uncertainty Preservation — 2 artifact hits ({"DM3": 1, "DM4C": 1})
- [DM3 DM3-00041] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない
- [DM4C DM4C-00083] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない
- corpus counts (system_type_adjudication.md): {"UNKNOWN": 2053, "IN_DOUBT": 62, "source": "system_type_adjudication.md measured counts"}

### Dependency Registry — 25 artifact hits ({"DM3": 10, "DM4C": 8, "DM5": 3, "DM10": 1, "DM11": 3})
- [DM3 DM3-00080] 2. 独立性は、検証者、実装、方法、入力ソース、権限、共有依存関係等に照らして評価する
- [DM3 DM3-00110] 有限グラフ上の単純な経路探索だけでは、運用上の到達可能性を確定できない場合がある。ガードが時間、外部システム、可変ポリシー、資源競合、権限の有効期間に依存する場合、その制約を評価しない限り `OPERATIONALLY_REACHABLE` と確定してはならない
- [DM3 DM3-00137] STEP-84 が決定するのは、依存関係変更に対して必要な制御要求と、その根拠・優先順位・期限である。次工程では、これらの要求を実際の制御主体へ配送し、適用・失敗・部分完了・結果不明を検証可能な状態として管理する契約を定義する

### Replay / Determinism — 19 artifact hits ({"DM3": 12, "DM4C": 5, "DM5": 2})
- [DM3 DM3-00093] RRA-OPEN-01  Recovery Acceptance Policy の規範的な承認主体
- [DM3 DM3-00155] STEP-124 の責務は、証拠の真正性・完全性・鮮度・適用範囲・意味的十分性・発行主体の権限を評価し、評価結果を記録することである。本 STEP-125 は、その評価結果が後続判断に採用された後、どの条件で有効性を維持し、失効し、伝播し、再評価され、Recovery の再認可へ接続されるかを規定する
- [DM3 DM3-00163] 再認可を複数回取得したこと、あるいは同じ再認可を複数の実行主体が参照できることだけを理由として、複数の Recovery 実行を許可してはならない

### Recovery / Safe-State — 46 artifact hits ({"DM3": 24, "DM4C": 12, "DM5": 5, "DM11": 5})
- [DM3 DM3-00046] 次工程では、STEP-123の復旧判断が依拠する外部実行証拠について、真正性・完全性・鮮度・発行主体・権威性・矛盾解決を定義する
- [DM3 DM3-00071] Incident Authority — 検知・封じ込め・復旧・再開を許可できる主体
- [DM3 DM3-00093] RRA-OPEN-01  Recovery Acceptance Policy の規範的な承認主体

### Audit / Observability — 49 artifact hits ({"DM3": 18, "DM4C": 17, "DM5": 9, "DM11": 5})
- [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM3 DM3-00018] 監査実行主体は、対象コーパスの内容を変更しない構成で動作しなければならない
- [DM3 DM3-00056] 未解決：実際の主体・権限モデル、承認者の信頼根拠、ポリシー失効・再評価規則、トランザクション状態機械との統合、監査証跡の永続化契約
- corpus counts (system_type_adjudication.md): {"Audit": 627, "source": "system_type_adjudication.md measured counts"}

### Registry Integrity — 14 artifact hits ({"DM3": 6, "DM4C": 5, "DM5": 2, "DM11": 1})
- [DM3 DM3-00173] | `CRP-OPEN-01` | Certificate Registry の正本 | 証明書状態の SSOT と権限主体
- [DM3 DM3-00176] 対象範囲は、明示的な Execution Scope Registry と依存関係スナップショットによって確定する。未登録の外部システムや観測不能な副作用が存在する可能性を、対象外として黙って除外してはならない
- [DM3 DM3-00213] 実際の主体・権限名は実装上の Registry で確定する。上表は責務境界の提案であり、現行実装の存在を意味しない

### Quarantine — 9 artifact hits ({"DM3": 3, "DM4C": 3, "DM5": 1, "DM11": 2})
- [DM3 DM3-00226] | `CCI-OPEN-11` | Quarantine の権限 | 隔離・解除の決定主体、証拠、監査要件
- [DM3 DM3-00302] 部分レコードの切り捨てや隔離を行う場合、対象バイト範囲、操作理由、実施主体、前後のダイジェスト、復旧判断を記録する。復旧により既存のCanonical Eventを黙って変更してはならない
- [DM3 DM3-00343] 隔離解除には、明示的な解除条件、検証証拠、裁定主体、対象範囲、使用した Profile Version を必要とする

### Distributed Consistency — 14 artifact hits ({"DM3": 6, "DM4C": 4, "DM5": 3, "DM10": 1})
- [DM3 DM3-00124] * 下流の状態を変更する権限を、LLM、キャッシュ、Projection、レプリカ、伝播ワーカーへ委譲すること
- [DM3 DM3-00151] | STEP-75: Membership / Fencing | 古い実行主体や分断された主体による操作を制御 |
- [DM3 DM3-00247] ただし、外部システムが Fencing Token を検証しない場合、Token の存在だけで古い Worker の外部効果を防止できると主張してはならない

## PART 2 — Protected assets (12)

| asset | prohibitions | invariants | obligations | protection |
|---|---|---|---|---|
| Canonical History / Canonical Truth | 4 | 6 | 0 | must_not + invariant |
| Canonical Commit & commit ordering | 10 | 29 | 2 | must_not + invariant + obligation |
| Authorization grants (revoked-state use prevention) | 2 | 22 | 1 | must_not + invariant + obligation |
| Audit trail / forensic evidence | 16 | 17 | 1 | must_not + invariant + obligation |
| Certificates & validity windows | 6 | 21 | 0 | must_not + invariant |
| Trust roots / keys | 0 | 4 | 0 |  + invariant |
| Quarantine states | 2 | 3 | 0 | must_not + invariant |
| Ledgers / registries | 4 | 5 | 0 | must_not + invariant |
| Acceptance decisions | 0 | 14 | 0 |  + invariant |
| Recovery / Safe-State integrity | 8 | 12 | 1 | must_not + invariant + obligation |
| Dependency registry completeness | 4 | 8 | 1 | must_not + invariant + obligation |
| Uncertain outcomes (OUTCOME_UNKNOWN / IN_DOUBT) | 0 | 1 | 1 |  + invariant + obligation |

Representative verbatim protections:
- Canonical History / Canonical Truth ← [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- Canonical History / Canonical Truth ← [DM3 DM3-00375] 検証主体は結果を報告できるが、独立検証の実施だけを根拠に Canonical History を変更してはならない
- Canonical Commit & commit ordering ← [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- Canonical Commit & commit ordering ← [DM3 DM3-00036] 受理状態の更新に Canonical Commit が必要な場合、権限ある主体が Commit Protocol を通じて実施する。ローカルの受理キャッシュだけを変更して、正規の受理状態も変更されたとみなしてはならない
- Authorization grants (revoked-state use prevention) ← [DM3 DM3-00252] 分散システム全体での原子的な失効を、実装証拠なしに仮定してはならない。失効の伝播遅延、未応答 Consumer、停止できない In-flight 操作について、明示的なリスク評価と封じ込め条件を必要とする
- Audit trail / forensic evidence ← [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- Audit trail / forensic evidence ← [DM3 DM3-00058] 未確定の境界条件： 特定の Audit Evidence が Commit 前提条件となるシステムでは、その証拠の永続化を Commit Protocol にどう結び付けるかを別途定義する。Telemetry 一般の可用性要件から推定してはならない
- Certificates & validity windows ← [DM3 DM3-00090] 2. アクセス権限や書込み制御が存在することを、管理者による改変が不可能である証明とみなしてはならない
- Certificates & validity windows ← [DM3 DM3-00169] `STALE_USE_NOT_DETECTED` は、定義済みの検査範囲で利用を検出しなかったことを意味する。対象集合の完全性が保証されない場合、システム全体で古い証明書の利用が存在しないと主張してはならない
- Trust roots / keys ← [DM4C DM4C-00131] Trust Anchor は、信頼判定の基準点として明示的に管理する。信頼連鎖は、その基準点から対象主体・証明書・権限情報までの検証関係を表す
- Trust roots / keys ← [DM4C DM4C-00132] Trust Policy の発行・改訂・承認主体は明示されなければならない
- Quarantine states ← [DM3 DM3-00302] 部分レコードの切り捨てや隔離を行う場合、対象バイト範囲、操作理由、実施主体、前後のダイジェスト、復旧判断を記録する。復旧により既存のCanonical Eventを黙って変更してはならない
- Ledgers / registries ← [DM3 DM3-00176] 対象範囲は、明示的な Execution Scope Registry と依存関係スナップショットによって確定する。未登録の外部システムや観測不能な副作用が存在する可能性を、対象外として黙って除外してはならない
- Ledgers / registries ← [DM3 DM3-00217] Registry、Outbox、Broker が単一トランザクションに参加できない場合、システムは「原子的公開が保証される」と主張してはならない
- Acceptance decisions ← [DM4C DM4C-00002] * `ACCEPTED_FOR_SCOPE` — 権限を持つ受入主体が、指定 Scope と制約の範囲で受け入れた
- Acceptance decisions ← [DM4C DM4C-00015] * Acceptance の裁定者が実際に適切な判断をしたこと
- Recovery / Safe-State integrity ← [DM3 DM3-00163] 再認可を複数回取得したこと、あるいは同じ再認可を複数の実行主体が参照できることだけを理由として、複数の Recovery 実行を許可してはならない
- Recovery / Safe-State integrity ← [DM3 DM3-00180] 照合に成功した主体が、残留リスクを自動的に受容したり、Recovery 再入場を承認したりしてはならない
- Dependency registry completeness ← [DM3 DM3-00110] 有限グラフ上の単純な経路探索だけでは、運用上の到達可能性を確定できない場合がある。ガードが時間、外部システム、可変ポリシー、資源競合、権限の有効期間に依存する場合、その制約を評価しない限り `OPERATIONALLY_REACHABLE` と確定してはならない
- Dependency registry completeness ← [DM3 DM3-00176] 対象範囲は、明示的な Execution Scope Registry と依存関係スナップショットによって確定する。未登録の外部システムや観測不能な副作用が存在する可能性を、対象外として黙って除外してはならない
- Uncertain outcomes (OUTCOME_UNKNOWN / IN_DOUBT) ← [DM4C DM4C-00083] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない

## PART 3 — Authority hierarchy (explicit evidence only)

Root authority: **Kernel** (DM9 AUT-033, classification A1 Root Authority, 1 of 35 entities).

- verbatim: | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- verbatim: | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- verbatim: | Kernel | Canonical History への Commit を行う唯一の権限主体 |

| tier bucket | entities |
|---|---|
| validation_authority | ENT-024 AUTHORITY_VALIDATOR, ENT-229 検証者 |
| review_authority | ENT-231 裁定者, AUT-021 承認主体, AUT-022 承認者, AUT-027 監査者, AUT-028 ADJUDICATOR, AUT-029 裁定主体 |
| execution_authority | ENT-226 ワーカー, ENT-228 実行主体, AUT-031 Authorized Publisher |
| scheduling_authority | AUT-035 Commit 順序を決める権限 |
| undefined (A6) | 22 entities: AUTHORITY, AUTHORITY_GAP, AUTHORITY_RULE_UNRESOLVED, AUTHORIZATION, CCC-GATE-E, DEFERRED_WITH_AUTHORITY, DR-09_AUTHORITY_DRIFT, GATED, OUT_OF_AUTHORITY, Orphaned Authorization, authority_matrix.md, authority_ref, システム, 主体, 管理者, 評価主体, 報告主体, 発行主体, 認可主体, Issuer, Writer, 権限主体 |

Delegation note: A4/A5 entities act under authorization contracts bound in DM9 (292/302 statements); delegation source = A1 statements, per DM9 method

## PART 4 — Core constitutional principles (9)

### P1. Canonical History is the sole canonical truth; only the Kernel Commit Authority finalizes changes to it.
- [DM3 DM3-00039] | Kernel | Canonical Commit の唯一の権限主体 | 未承認の状態変更 |
- [DM3 DM3-00040] | Kernel | Canonical Commit の唯一の権限主体 | LLM 等への Commit 権限委譲 |
- [DM3 DM3-00042] | `ADL-INV-01` | Canonical Commit の唯一の権限主体は Kernel である
- [DM3 DM3-00099] Kernel                \= 正規履歴への Commit の唯一の権限主体

### P2. No component may modify Canonical History outside the Commit Protocol; direct mutation is prohibited.
- [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM3 DM3-00375] 検証主体は結果を報告できるが、独立検証の実施だけを根拠に Canonical History を変更してはならない
- [DM4C DM4C-00111] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM4C DM4C-00343] 検証主体は結果を報告できるが、独立検証の実施だけを根拠に Canonical History を変更してはならない

### P3. Uncertainty is preserved, never collapsed: an unknown outcome is not abandonment and must not be rounded to success/failure.
- [DM3 DM3-00041] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない
- [DM4C DM4C-00083] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない

### P4. Every permission is paired with an explicit prohibition (guard + deterrence); prohibitions are the dominant explicit predicate class.
- [DM3 DM3-00006] 職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。具体的な分離要件が未確定の場合は、既存の権限・セキュリティ契約との整合を確認する
- [DM3 DM3-00010] NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない
- [DM3 DM3-00036] 受理状態の更新に Canonical Commit が必要な場合、権限ある主体が Commit Protocol を通じて実施する。ローカルの受理キャッシュだけを変更して、正規の受理状態も変更されたとみなしてはならない

### P5. Authority is evidence-bound: operations require authority evidence bound to identity, position, and outcome.
- [DM3 DM3-00032] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM4C DM4C-00349] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM11 E-042] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける

### P6. Revocation propagates: invalidation of a decision must revalidate dependents; revocation creates no new execution authority by itself.
- [DM3 DM3-00027] | Policy Authority | Policy を制定・承認・改訂・失効させる権限主体 |
- [DM3 DM3-00056] 未解決：実際の主体・権限モデル、承認者の信頼根拠、ポリシー失効・再評価規則、トランザクション状態機械との統合、監査証跡の永続化契約
- [DM3 DM3-00061] | `CON-T-17` | Authority の失効と旧ワーカーの処理 | 失効後の権限による Commit を防止 |
- [DM3 DM3-00092] 6. 認可主体、権限ポリシー、有効期間、失効条件の参照可能性

### P7. Recovery and replay are deterministic reconstructions of state from canonical history, not heuristics.
- [DM3 DM3-00093] RRA-OPEN-01  Recovery Acceptance Policy の規範的な承認主体
- [DM3 DM3-00155] STEP-124 の責務は、証拠の真正性・完全性・鮮度・適用範囲・意味的十分性・発行主体の権限を評価し、評価結果を記録することである。本 STEP-125 は、その評価結果が後続判断に採用された後、どの条件で有効性を維持し、失効し、伝播し、再評価され、Recovery の再認可へ接続されるかを規定する
- [DM3 DM3-00163] 再認可を複数回取得したこと、あるいは同じ再認可を複数の実行主体が参照できることだけを理由として、複数の Recovery 実行を許可してはならない
- [DM3 DM3-00180] 照合に成功した主体が、残留リスクを自動的に受容したり、Recovery 再入場を承認したりしてはならない

### P8. LLM output is confined to candidate generation and critique; adjudication authority rests on deterministic validators and adjudicators.
- [DM3 DM3-00009] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- [DM3 DM3-00011] * `REJECT` の裁定が権限ある主体によって行われている
- [DM3 DM3-00012] | NFA-T-02 | 裁定者の権限不明 | 裁定を確定しない |
- corpus anchor: system_type_adjudication.md §5 quote: 'LLMは「候補生成」と「批判（Critique）」のレイヤーに閉じ込め、正当性や遷移の裁定権限はすべて決定的検証器に集中'

### P9. Replication is evidence, not authority: replica counts or digest agreement never establish canonical commit authority.
- [DM3 DM3-00124] * 下流の状態を変更する権限を、LLM、キャッシュ、Projection、レプリカ、伝播ワーカーへ委譲すること
- [DM4C DM4C-00030] * 下流の状態を変更する権限を、LLM、キャッシュ、Projection、レプリカ、伝播ワーカーへ委譲すること
- corpus anchor: system_type_adjudication.md §5 quote: 'レプリカは『証拠』であって『権限』ではない … 単一の正準 Commit 権限（Commit Authority）'

## PART 5 — Minimal governance kernel (8 components)

### commit_authority_boundary — preserves P1, P2, P9
- role: sole finalization boundary over Canonical History
- authority anchor: AUT-033 Kernel (A1)
- evidence: DM3-00178, DM3-00289, DM4C-00107, DM4C-00108, AUT-035(commit-ordering authority)

### canonical_history_ledger — preserves P2, P7
- role: append-positioned canonical record of events/commits
- evidence: DM3-00010, DM3-00032

### validation_gate_plane — preserves P4, P8
- role: deterministic PASS/FAIL gates and validator qualification
- evidence: ENT-229, AUT-028, DM4C-00141

### prohibition_guard_set — preserves P4
- role: explicit must_not constraints attached to every permission
- evidence: DM5:DM4C-00020, DM5:DM4C-00021, DM5:DM4C-00047

### uncertainty_preservation — preserves P3
- role: UNKNOWN/IN_DOUBT retained with resolution conditions and escalation
- evidence: DM3-00041

### authorization_revocation_propagation — preserves P5, P6
- role: revocation invalidation + dependent revalidation
- evidence: DM3-00276

### evidence_registry — preserves P5
- role: ledger/registry of evidence and audit records
- evidence: DM4C registry hits

### adjudication_anchor — preserves P8
- role: review/adjudication authority over conflicts
- evidence: ENT-231, AUT-029, DM3-00118

Components are constitutional boundaries, not pipelines: DM11 measured 0 directed transition edges, so no ordering/workflow is asserted.

## PART 6 — Completion assessment

Normatively present:
- Root authority defined: DM9: 1 entity classified A1 (AUT-033 Kernel); verbatim 'Canonical History への変更を確定する唯一の権限主体' (DM3-00178)
- Authority classes with holders: DM9 classes: A2 2, A3 6, A4 3, A5 1
- Invariant constitution: DM4C: 376 invariants, enforcement classes assigned
- Prohibition set: DM3: 66 ProhibitionFacts; DM5: 66 prohibition IR nodes; DM6 must_not EXPLICIT
- Authorization contracts: DM9: 292/302 statements bound
- State vocabulary (adjudicated): DM10: 16 verified states (gate/validation/authorization outcomes)
- Commit-ordering authority: DM9 AUT-035 'Commit 順序を決める権限' (A5, STEP-39)

Referenced but not normatively defined:
- Governance Policy for transition approval: DM4C-00370 verbatim: '認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う' — policy itself not in corpus evidence
- Scheduler authority holder: DM9 unresolved: Scheduler — 'no scheduler/schedule token in any input file (0 hits)'
- Reviewer entity as named holder: DM9 unresolved: Reviewer (entity name) — evidence exists only as 裁定者/独立レビュー statements
- Undefined authority concepts: DM9: 22 entities classified A6 Undefined (inventory in constitution_layers.json part3)
- Normative maturity: DM2 records: 191 chapters carry VERSION 0.1.0-draft (draft normative status)
- STEP-5 chapter: system_type_adjudication.md §1: gap STEP-5 (chapters_index audit record)
- Operational semantics for UNKNOWN/IN_DOUBT states: DM3-00041 defines the obligation; DM11 shows 0 directed edges, so lifecycle behavior is referenced but not normatively closed
- Trust-root/key-rotation authority holders: Trust/Key protected (DM4C hits) but issuer/writer authority entities (AUT-025, AUT-030, AUT-032) remain A6 Undefined

## FINAL STATEMENT

"The irreducible core of Chron-LLM Canonical History Governance is the Kernel Commit Authority — the sole authority subject that finalizes changes to Canonical History — exercised only through evidence-bound, revocable authorization guarded by explicit prohibitions, deterministic validation gates, and preserved uncertainty (UNKNOWN/IN_DOUBT), such that Canonical History remains the only canonical truth."

Support: DM3-00178/00289 verbatim root phrases (唯一の権限主体), DM3-00010 direct-mutation prohibition,
DM3-00041 uncertainty preservation obligation, 66 must_not EXPLICIT predicates (DM6), DM3-00276
revocation-follows-contracts rule, DM9 A1/A2/A3/A4/A5 holder classes, DM11 zero directed edges.

