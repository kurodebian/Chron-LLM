# DM9 Authority Catalog

Date: 2026-11-24 | Deterministic lexical extraction over DM8 ontology, DM4C invariants, DM5 IR. No inference.

| entity | name | tier | classification | scope | constraints | targets | boundaries | steps |
|---|---|---|---|---|---|---|---|---|
| ENT-021 | AUTHORITY | A | A6 Undefined | 4 | 2 | 7 | 7 | 7 |
| ENT-022 | AUTHORITY_GAP | A | A6 Undefined | 0 | 0 | 2 | 4 | 1 |
| ENT-023 | AUTHORITY_RULE_UNRESOLVED | A | A6 Undefined | 0 | 0 | 0 | 3 | 1 |
| ENT-024 | AUTHORITY_VALIDATOR | A | A2 Validation Authority | 1 | 1 | 1 | 1 | 1 |
| ENT-025 | AUTHORIZATION | A | A6 Undefined | 2 | 0 | 1 | 2 | 1 |
| ENT-028 | CCC-GATE-E | A | A6 Undefined | 0 | 0 | 2 | 0 | 1 |
| ENT-049 | DEFERRED_WITH_AUTHORITY | A | A6 Undefined | 2 | 2 | 1 | 0 | 1 |
| ENT-056 | DR-09_AUTHORITY_DRIFT | A | A6 Undefined | 0 | 0 | 1 | 2 | 1 |
| ENT-072 | GATED | A | A6 Undefined | 3 | 3 | 2 | 4 | 1 |
| ENT-149 | OUT_OF_AUTHORITY | A | A6 Undefined | 2 | 0 | 1 | 2 | 1 |
| ENT-150 | Orphaned Authorization | A | A6 Undefined | 0 | 0 | 1 | 2 | 1 |
| ENT-220 | authority_matrix.md | A | A6 Undefined | 0 | 0 | 2 | 2 | 2 |
| ENT-221 | authority_ref | A | A6 Undefined | 0 | 0 | 1 | 0 | 1 |
| ENT-225 | システム | A | A6 Undefined | 48 | 61 | 15 | 41 | 45 |
| ENT-226 | ワーカー | A | A4 Execution Authority | 2 | 5 | 3 | 13 | 3 |
| ENT-227 | 主体 | A | A6 Undefined | 211 | 232 | 267 | 143 | 122 |
| ENT-228 | 実行主体 | A | A4 Execution Authority | 25 | 36 | 22 | 11 | 24 |
| ENT-229 | 検証者 | A | A2 Validation Authority | 2 | 14 | 6 | 2 | 8 |
| ENT-230 | 管理者 | A | A6 Undefined | 5 | 3 | 2 | 5 | 4 |
| ENT-231 | 裁定者 | A | A3 Review Authority | 2 | 8 | 12 | 4 | 10 |
| AUT-021 | 承認主体 | B | A3 Review Authority | 7 | 16 | 28 | 6 | 23 |
| AUT-022 | 承認者 | B | A3 Review Authority | 0 | 6 | 7 | 3 | 8 |
| AUT-023 | 評価主体 | B | A6 Undefined | 0 | 1 | 1 | 1 | 1 |
| AUT-024 | 報告主体 | B | A6 Undefined | 0 | 0 | 3 | 0 | 1 |
| AUT-025 | 発行主体 | B | A6 Undefined | 8 | 6 | 14 | 2 | 9 |
| AUT-026 | 認可主体 | B | A6 Undefined | 7 | 7 | 10 | 6 | 9 |
| AUT-027 | 監査者 | B | A3 Review Authority | 0 | 1 | 1 | 0 | 1 |
| AUT-028 | ADJUDICATOR | B | A3 Review Authority | 0 | 0 | 1 | 0 | 1 |
| AUT-029 | 裁定主体 | B | A3 Review Authority | 5 | 5 | 19 | 3 | 17 |
| AUT-030 | Issuer | B | A6 Undefined | 1 | 0 | 2 | 1 | 2 |
| AUT-031 | Authorized Publisher | B | A4 Execution Authority | 0 | 0 | 1 | 0 | 1 |
| AUT-032 | Writer | B | A6 Undefined | 0 | 2 | 0 | 2 | 1 |
| AUT-033 | Kernel | B | A1 Root Authority | 9 | 3 | 12 | 3 | 14 |
| AUT-034 | 権限主体 | C | A6 Undefined | 10 | 5 | 41 | 12 | 30 |
| AUT-035 | Commit 順序を決める権限 | C | A5 Scheduling Authority | 0 | 0 | 0 | 2 | 1 |

## Unresolved focus concepts

- Scheduler — no scheduler/schedule token in any input file (0 hits) -> A6 Undefined
- Reviewer (entity name) — no entity named Reviewer/reviewer; レビュー evidence exists only as 裁定者/独立レビュー statements -> A6 Undefined

## Explicit authority contracts (authorization statements per entity)

### ENT-021 AUTHORITY [A6 Undefined]
- [DM4C-00008|dm4c|STEP-108] * `AUTHORITY_GAP`: 必要な決定主体・権限規則が特定できない可能性がある
- [DM4C-00010|dm4c|STEP-168] * `OUT_OF_AUTHORITY`：裁定主体の権限範囲を超えている
- [DM4C-00079|dm4c|STEP-54] `DEFERRED_WITH_AUTHORITY` を利用する場合は、権限を持つ主体、承認記録、対象 Scope、期限または再評価条件を明示する必要がある
- [DM4C-00141|dm4c|STEP-85] | `AUTHORITY_VALIDATOR` | 要求・対象・実行主体の権限検証 | 実行結果を捏造できない |
- [DM4C-00142|dm4c|STEP-162b] | `AUTHORITY` | 権限主体・権限レジストリ上の識別対象 |
- [DM4C-00156|dm4c|STEP-118] | `DR-09_AUTHORITY_DRIFT` | 認可主体・権限・委任の変化 |
- [DM4C-00218|dm4c|STEP-108] | NAC-T-07 | 権限主体の定義が欠落 | `AUTHORITY_GAP` 候補 |

### ENT-022 AUTHORITY_GAP [A6 Undefined]
- [DM4C-00008|dm4c|STEP-108] * `AUTHORITY_GAP`: 必要な決定主体・権限規則が特定できない可能性がある
- [DM4C-00218|dm4c|STEP-108] | NAC-T-07 | 権限主体の定義が欠落 | `AUTHORITY_GAP` 候補 |

### ENT-024 AUTHORITY_VALIDATOR [A2 Validation Authority]
- [DM4C-00141|dm4c|STEP-85] | `AUTHORITY_VALIDATOR` | 要求・対象・実行主体の権限検証 | 実行結果を捏造できない |

### ENT-025 AUTHORIZATION [A6 Undefined]
- [DM4C-00029|dm4c|STEP-162b] * ORPHANED AUTHORIZATION: 有効な根拠、対象、発行主体、権限範囲またはライフサイクル接続を確認できない認可記録

### ENT-028 CCC-GATE-E [A6 Undefined]
- [DM4C-00144|dm4c|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ
- [DM4C-00144|dm5|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ

### ENT-049 DEFERRED_WITH_AUTHORITY [A6 Undefined]
- [DM4C-00079|dm4c|STEP-54] `DEFERRED_WITH_AUTHORITY` を利用する場合は、権限を持つ主体、承認記録、対象 Scope、期限または再評価条件を明示する必要がある

### ENT-056 DR-09_AUTHORITY_DRIFT [A6 Undefined]
- [DM4C-00156|dm4c|STEP-118] | `DR-09_AUTHORITY_DRIFT` | 認可主体・権限・委任の変化 |

### ENT-072 GATED [A6 Undefined]
- [DM4C-00320|dm4c|STEP-28] 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験
- [DM4C-00320|dm5|STEP-28] 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験

### ENT-149 OUT_OF_AUTHORITY [A6 Undefined]
- [DM4C-00010|dm4c|STEP-168] * `OUT_OF_AUTHORITY`：裁定主体の権限範囲を超えている

### ENT-150 Orphaned Authorization [A6 Undefined]
- [DM4C-00173|dm4c|STEP-137] | `Orphaned Authorization` | 定義済みの Scope 内で、必要な所有主体・有効な Certificate・正当な Consumer Binding・承認済み依存関係のいずれかを解決できない Authorization |

### ENT-220 authority_matrix.md [A6 Undefined]
- [DM4C-00139|dm4c|STEP-160, STEP-161b] | `authority_matrix.md` | 主体別の権限境界 |
- [DM4C-00139|dm5|STEP-160, STEP-161b] | `authority_matrix.md` | 主体別の権限境界 |

### ENT-221 authority_ref [A6 Undefined]
- [DM4C-00140|dm4c|STEP-26] | `authority_ref` | 発行を許可された主体・権限契約 |

### ENT-225 システム [A6 Undefined]
- [DM4C-00022|dm4c|STEP-177] * Consumer と外部システムへの許可情報
- [DM4C-00034|dm4c|STEP-103] * 外部システムの状態を直接変更する権限
- [DM4C-00035|dm4c|STEP-182] * 外部システムの記録は、その外部システムが生成した事実の証拠として扱う。Chron-LLM の Commit 成立を単独で決定する権限は持たない
- [DM4C-00036|dm4c|STEP-91] * 外部システム上の操作・予約・権限
- [DM4C-00073|dm4c|STEP-134] 8. システム全体の復旧認定と、運用再開の許可を分離する
- [DM4C-00075|dm4c|STEP-213] 9. 観測システム自身の障害、権限、独立性、時計および伝送遅延の扱い
- [DM4C-00201|dm4c|STEP-75] | DMS-OPEN-11 | 外部システムが fencing を実装できない場合の許可範囲は何か
- [DM4C-00219|dm4c|STEP-100] | NAE-OPEN-12 | 外部システムへの採用効果の権限 | 外部連携・照合契約 |
- [DM4C-00243|dm4c|STEP-182] | OI-182-13 | 競合解決権限 | システム別の証明可能範囲 |
- [DM4C-00293|dm4c|STEP-142] 両契約の状態を照合する場合も、各システムが保持する証拠と権限の境界を維持する
- [DM4C-00324|dm4c|STEP-196] 実際の権限主体、委任規則、署名要件は別途確定が必要である。上表は責務の論理的分離を定義するもので、既存システムに当該ロールが実装されていることを示さない
- [DM4C-00334|dm4c|STEP-129] 期間の長さ、観測頻度、対象範囲、欠測許容条件は、本契約案では固定しない。これらは対象システムのリスクと監視能力に応じて別途裁定する
- [DM4C-00342|dm4c|STEP-74] 本契約は、複数のプロセス、ノード、メッセージング基盤、外部システムにまたがる処理について、順序・因果関係・分断中の権限・再接続後の整合性回復を区別し、検証可能な契約候補として定義する
- [DM4C-00355|dm4c|STEP-146] 競合は、信頼ポリシー、因果関係、発行権限、完全性証明、外部システムの契約に基づいて評価する。規範で解決方法が定義されていない競合は `STATE_CONFLICT_DETECTED` または `OUTCOME_UNRESOLVED` として保持する
- [DM4C-00356|dm4c|STEP-69] 縮退は、システム全体を無条件に停止することでも、障害能力を無条件に使い続けることでもない。事前定義された能力別ポリシーに従い、許可された操作範囲を縮小する制御として扱う

### ENT-226 ワーカー [A4 Execution Authority]
- [DM4C-00030|dm4c|STEP-81] * 下流の状態を変更する権限を、LLM、キャッシュ、Projection、レプリカ、伝播ワーカーへ委譲すること
- [DM4C-00063|dm4c|STEP-81] 4. 伝播ワーカーは、権限検証済みイベントに基づく処理を提案・実行できるが、正本 History を独自に Commit できない
- [DM4C-00148|dm4c|STEP-39] | `CON-T-17` | Authority の失効と旧ワーカーの処理 | 失効後の権限による Commit を防止 |

### ENT-227 主体 [A6 Undefined]
- [DM4C-00001|dm4c|STEP-115] * `ACCEPTANCE_SUSPENDED` は、既存規範上の権限を持つ主体が、判断の利用を一時停止した状態である
- [DM4C-00002|dm4c|STEP-50] * `ACCEPTED_FOR_SCOPE` — 権限を持つ受入主体が、指定 Scope と制約の範囲で受け入れた
- [DM4C-00003|dm4c|STEP-134] * `ACCEPTED`: 権限ある主体が、範囲と期限を限定して残留リスクを受容した
- [DM4C-00004|dm4c|STEP-130] * `ACCEPTED`: 権限ある主体が、適用ポリシーに従って受容した
- [DM4C-00005|dm4c|STEP-177] * `ADJUDICATION` は、権限を持つ裁定主体が判断を確定する
- [DM4C-00006|dm4c|STEP-185] * `ADJUDICATOR`: 差異の原因・影響・処置を評価する権限主体または承認済み手続き
- [DM4C-00007|dm4c|STEP-84] * `APPROVED` は、所定の権限主体が承認した状態を示す
- [DM4C-00008|dm4c|STEP-108] * `AUTHORITY_GAP`: 必要な決定主体・権限規則が特定できない可能性がある
- [DM4C-00009|dm4c|STEP-180] * `DELETION_AUTHORIZED`：権限ある主体が削除を認可した
- [DM4C-00010|dm4c|STEP-168] * `OUT_OF_AUTHORITY`：裁定主体の権限範囲を超えている
- [DM4C-00011|dm4c|STEP-107] * `REJECT` の裁定が権限ある主体によって行われている
- [DM4C-00012|dm4c|STEP-174] * `REVOKED`: 権限ある主体による失効が正式に記録された状態
- [DM4C-00013|dm4c|STEP-101] * `REVOKED`: 権限を持つ主体が明示的に取り消した状態
- [DM4C-00014|dm4c|STEP-134] * `TRANSFERRED`: 責任主体の変更が正式に承認され、引き継ぎが記録された
- [DM4C-00016|dm4c|STEP-142] * Authorization: 発行主体の権限
- [DM4C-00017|dm4c|STEP-197] * Bootstrap の実行主体には、Bootstrap だけを根拠とする Canonical History の書込み権限を与えない
- [DM4C-00018|dm4c|STEP-102] * Canonical Commit を許可された主体
- [DM4C-00019|dm4c|STEP-140] * Certificate 発行主体と認可主体の権限分離
- [DM4C-00024|dm4c|STEP-124] * G-B — Producer Authority: 発行主体の権限が Claim Type と Scope に結び付いている
- [DM4C-00025|dm4c|STEP-84] * Kernel の正規コミット権限を他主体へ移すこと
- [DM4C-00026|dm4c|STEP-153] * Kernel は、正式な Commit の唯一の権限主体である
- [DM4C-00027|dm4c|STEP-66] * LLM を認可判断または強制制御の権限主体にすること
- [DM4C-00028|dm4c|STEP-112] * Oracle の期待結果を作成した主体と承認した主体の独立性が、要求されるポリシーを満たさない
- [DM4C-00029|dm4c|STEP-162b] * ORPHANED AUTHORIZATION: 有効な根拠、対象、発行主体、権限範囲またはライフサイクル接続を確認できない認可記録
- [DM4C-00031|dm4c|STEP-140] * 例外承認は、対象・理由・期間・責任主体・残留リスクに結び付ける
- [DM4C-00032|dm4c|STEP-125] * 判断主体の権限スコープ
- [DM4C-00033|dm4c|STEP-81] * 取消し・失効・無効化の権限主体やポリシーの最終決定
- [DM4C-00037|dm4c|STEP-125] * 実行主体・Capability・対象リソースの権限評価
- [DM4C-00038|dm4c|STEP-127] * 実行境界で許可リースを検証する主体
- [DM4C-00039|dm4c|STEP-127] * 復旧処理を実行する主体の許可リース
- [DM4C-00040|dm4c|STEP-153] * 権限のない主体による Finding の閉鎖、証拠の置換、判定の変更を防止する
- [DM4C-00041|dm4c|STEP-141] * 権限のない主体による Publication の再作成、上書き、取消し、再試行を拒否する
- [DM4C-00042|dm4c|STEP-84] * 権限ゲート: 承認主体、評価主体、実行主体の権限が分離されているか
- [DM4C-00043|dm4c|STEP-128] * 権限主体またはポリシー版を検証できない
- [DM4C-00044|dm4c|STEP-128] * 残留リスクを受容する権限主体の確定
- [DM4C-00045|dm4c|STEP-128] * 残留リスクを受容できる権限主体
- [DM4C-00046|dm4c|STEP-153] * 監査者、承認者、Commit 実行主体の責任を明示する
- [DM4C-00048|dm4c|STEP-129] * 裁定には、根拠、権限主体、ポリシー版、影響範囲および再検証対象を記録する
- [DM4C-00049|dm4c|STEP-128] * 裁定時は、根拠、決定主体、適用範囲、ポリシー版、影響する実行・リソース・認可を記録する
- [DM4C-00050|dm4c|STEP-81] * 要求主体、権限主体、適用ポリシー
- [DM4C-00051|dm4c|STEP-81] * 要求主体と認可主体の権限が対象スコープに対して有効である
- [DM4C-00052|dm4c|STEP-124] * 証拠の Digest が一致しても、発行主体の権限や主張の真実性が自動的に成立するわけではない
- [DM4C-00053|dm4c|STEP-209] * 証拠の保持主体・保管場所・アクセス権限
- [DM4C-00058|dm4c|STEP-185] 3. `QUALIFICATION_PASSED → CERTIFIED` は、権限を持つ認定主体による明示的な裁定を必要とする
- [DM4C-00059|dm4c|STEP-123] 3. `RECOVERY_ESCALATED`：自動裁定できない問題を権限ある主体へ引き渡した
- [DM4C-00060|dm4c|STEP-133] 3. ブレーカー解除の許可主体は、解除の外部効果を検証済みと宣言する権限を自動的には持たない
- [DM4C-00061|dm4c|STEP-185] 3. 裁定記録には、対象差異、参照証拠、判断理由、判断主体、適用 Policy、処置を含める
- [DM4C-00062|dm4c|STEP-58] 4. 主体の登録、鍵の登録、Authority Assertion の登録は、権限付与と同義ではない
- [DM4C-00064|dm4c|STEP-134] 4. 受容主体が対象リスクに対する権限を持つ
- [DM4C-00065|dm4c|STEP-183] 4. 承認主体・承認証拠・有効期間・検証プロファイルを追跡可能にする
- [DM4C-00066|dm4c|STEP-125] 4. 権限検証: 判断主体の権限とスコープ
- [DM4C-00067|dm4c|STEP-194] 4. 解除権限を持つ主体と適用ポリシーが明示されていること
- [DM4C-00068|dm4c|STEP-128] 6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる
- [DM4C-00070|dm4c|STEP-118] 6. 許可された主体だけが、既存 Commit Protocol に従って修正イベントを提案・コミットする
- [DM4C-00071|dm4c|STEP-60] 6. 認可主体、権限ポリシー、有効期間、失効条件の参照可能性
- [DM4C-00077|dm4c|STEP-86] `COMPLETE_WITH_LIMITATIONS` を利用できるのは、承認済み契約が限定完了を明示的に許容し、その範囲・条件・責任主体・残留リスクを検証可能にしている場合に限る
- [DM4C-00079|dm4c|STEP-54] `DEFERRED_WITH_AUTHORITY` を利用する場合は、権限を持つ主体、承認記録、対象 Scope、期限または再評価条件を明示する必要がある
- [DM4C-00084|dm4c|STEP-123] `RECOVERY_COMPLETED_WITH_LIMITATIONS` は、未解決事項が存在しないという意味ではない。許容された制限、未解決事項、残留リスク、裁定主体を明示する必要がある
- [DM4C-00088|dm4c|STEP-217] Acceptanceを付与する主体は、対象Decisionについて採択済みGovernance規則が定める権限を持たなければならない
- [DM4C-00089|dm4c|STEP-57] Acceptance を決定する主体は、当該 Acceptance に必要な権限を有していなければならない
- [DM4C-00090|dm4c|STEP-65] ADL-OPEN-02  状態遷移を許可する権限主体
- [DM4C-00091|dm4c|STEP-51] Authority Verification は、承認主体・承認記録・適用範囲・有効期間・ソース同一性など、別途定義された証拠に基づいて実施する
- [DM4C-00092|dm4c|STEP-57] Authority — その主体が対象の判断・文書・範囲について権限を持つか
- [DM4C-00093|dm4c|STEP-198] Authority — 発行主体が対象の採用行為を実行する権限を持つか
- [DM4C-00094|dm4c|STEP-57] Authority は、特定主体が特定の対象・操作・範囲・期間について判断できる権限を持つかを検証する
- [DM4C-00095|dm4c|STEP-42] Capability は、特定主体が特定条件下で特定操作を要求または実行できることを示す権限表現の候補である
- [DM4C-00096|dm4c|STEP-209] Closure Decision が正規の権限主体によって記録されている
- [DM4C-00097|dm4c|STEP-142] Consumer は、署名検証に使用された主体が当該 Certificate の発行を許可されていることを確認する
- [DM4C-00098|dm4c|STEP-197] Contract Adoption — 特定の契約・バージョンが、権限を持つ主体によって正式採用されたか
- [DM4C-00099|dm4c|STEP-114] CPG-INV-11 — Exception Authority: 例外は指定された権限主体の承認を必要とする
- [DM4C-00100|dm4c|STEP-62] CRO-OPEN-07  承認・有効化・停止・失効の権限主体
- [DM4C-00101|dm4c|STEP-42] Delegation は、権限を別の主体に委任する操作である
- [DM4C-00102|dm4c|STEP-112] Digest は改変検出の一要素であり、作成主体の真正性、承認権限、実行の実在性、意味的正しさを単独で証明しない。真正性が要求される場合は、既存の署名・鍵管理・権限検証契約に接続する
- [DM4C-00104|dm4c|STEP-42] Identity は主体の識別、Authentication は主体の主張の検証、Authorization は特定操作の許可判定を表す
- [DM4C-00105|dm4c|STEP-44] Incident Authority — 検知・封じ込め・復旧・再開を許可できる主体
- [DM4C-00107|dm4c|STEP-64] Kernel                \= 正規履歴への Commit の唯一の権限主体
- [DM4C-00109|dm4c|STEP-181] Leaseの存在は、実行主体が現時点でも排他的権限を持つことを無条件に保証しない
- [DM4C-00110|dm4c|STEP-42] LLM は提案生成主体であり、それ自体に Canonical Commit 権限を与えない
- [DM4C-00112|dm4c|STEP-61] OCM-OPEN-04  Capability Matrix の承認主体と有効化条件
- [DM4C-00113|dm4c|STEP-174] OI-174-06: 停止要求の優先順位が競合した場合の裁定主体
- [DM4C-00115|dm4c|STEP-175] OI-175-03: 同一識別子の矛盾を裁定する正式な権限主体
- [DM4C-00118|dm4c|STEP-42] Policy Authority — Policy を作成・変更・承認できる主体
- [DM4C-00119|dm4c|STEP-216] Readinessは、Acceptance Decisionを行う権限主体に対する準備完了の評価であり、Acceptanceの付与ではない
- [DM4C-00120|dm4c|STEP-215] Recovery後も残る既知のリスクについて、許可された責任主体が、明示された範囲・期間・条件・監視・失効条件のもとで受容を承認する決定
- [DM4C-00122|dm4c|STEP-158] Repair Proposal の承認と実行主体の分離
- [DM4C-00123|dm4c|STEP-68] Residual Risk Acceptance — 復旧後に残存するリスクが明示され、権限を持つ主体によって受容または拒否されたか
- [DM4C-00124|dm4c|STEP-217] Revocationは、権限ある主体が規定された理由と手続に従ってAcceptanceを失効させるDecisionである
- [DM4C-00125|dm4c|STEP-45] Role Separation — 同一主体による提案・承認・実行・検証の許容範囲
- [DM4C-00126|dm4c|STEP-60] RRA-OPEN-01  Recovery Acceptance Policy の規範的な承認主体
- [DM4C-00127|dm4c|STEP-166] Sealing の権限主体と改訂承認規則
- [DM4C-00128|dm4c|STEP-216] Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する
- [DM4C-00129|dm4c|STEP-166] Snapshot と Run の完成を正式に認定する主体・証拠・承認手続き
- [DM4C-00131|dm4c|STEP-57] Trust Anchor は、信頼判定の基準点として明示的に管理する。信頼連鎖は、その基準点から対象主体・証明書・権限情報までの検証関係を表す
- [DM4C-00132|dm4c|STEP-124] Trust Policy の発行・改訂・承認主体は明示されなければならない
- [DM4C-00133|dm4c|STEP-173] V \= 対象成果物・主体・権限・義務のノード集合
- [DM4C-00134|dm4c|STEP-122] | `ADL-INV-01` | Canonical Commit の唯一の権限主体は Kernel である
- [DM4C-00135|dm4c|STEP-122] | `ADL-OPEN-02` | 分散環境における競合裁定の権威主体 |
- [DM4C-00136|dm4c|STEP-65] | `ADL-T-12` | 主体権限変更 | 影響する認可を再評価する |
- [DM4C-00137|dm4c|STEP-43] | `ADV-03` | 権限の限定された認証済み主体 | Capability Scope・権限昇格 |
- [DM4C-00138|dm4c|STEP-112] | `ATF-OPEN-05` | Fixture の承認主体と責務分離要件 |
- [DM4C-00139|dm4c|STEP-160, STEP-161b] | `authority_matrix.md` | 主体別の権限境界 |
- [DM4C-00140|dm4c|STEP-26] | `authority_ref` | 発行を許可された主体・権限契約 |
- [DM4C-00141|dm4c|STEP-85] | `AUTHORITY_VALIDATOR` | 要求・対象・実行主体の権限検証 | 実行結果を捏造できない |
- [DM4C-00142|dm4c|STEP-162b] | `AUTHORITY` | 権限主体・権限レジストリ上の識別対象 |
- [DM4C-00143|dm4c|STEP-143] | `CCC-ART-03` | Report Authentication Contract | 報告主体の真正性・権限
- [DM4C-00144|dm4c|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ
- [DM4C-00146|dm4c|STEP-142] | `CCI-OPEN-11` | Quarantine の権限 | 隔離・解除の決定主体、証拠、監査要件
- [DM4C-00147|dm4c|STEP-162b] | `CLOSURE_CANDIDATE → ADJUDICATION_PENDING` | 判定主体・権限・判定対象ダイジェストが固定されている |
- [DM4C-00150|dm4c|STEP-114] | `CPG-T-11` | 権限未確認の主体による例外承認 | 例外を有効化しない |
- [DM4C-00151|dm4c|STEP-127] | `CRP-INV-08` | 署名の有効性と発行主体の権限を別々に検証する
- [DM4C-00152|dm4c|STEP-127] | `CRP-OPEN-01` | Certificate Registry の正本 | 証明書状態の SSOT と権限主体
- [DM4C-00153|dm4c|STEP-127] | `CRP-OPEN-02` | 失効権限 | 証明書種別ごとの失効可能主体と委任規則
- [DM4C-00154|dm4c|STEP-127] | `CRP-T-06` | ACK の署名は有効だが、発行主体の権限がない
- [DM4C-00155|dm4c|STEP-84] | `DIP-OPEN-06` | ポリシー競合解決 | 優先順位、同順位競合、裁定主体 |
- [DM4C-00156|dm4c|STEP-118] | `DR-09_AUTHORITY_DRIFT` | 認可主体・権限・委任の変化 |
- [DM4C-00157|dm4c|STEP-125] | `EAL-G-D` | 失効権限 | 失効主体・権限・範囲を検証可能
- [DM4C-00158|dm4c|STEP-125] | `EAL-INV-04` | 権限のない主体は受理・失効・再認可を確定できない
- [DM4C-00159|dm4c|STEP-125] | `EAL-OPEN-03` | 失効権限モデル | 失効主体、委任、権限撤回の扱い
- [DM4C-00161|dm4c|STEP-86] | `ECL-OPEN-15` | 外部状態との不一致 | 照合責任、裁定主体、未解決時の制限 |
- [DM4C-00162|dm4c|STEP-57] | `EVA-T-03` | 身元不明の主体による権限主張 |
- [DM4C-00163|dm4c|STEP-181] | `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |
- [DM4C-00164|dm4c|STEP-55] | `FLC-T-06` | 承認主体の権限が不明 | 実行をブロック |
- [DM4C-00165|dm4c|STEP-45] | `GOV-T-02` | 権限のない主体の承認 | 拒否 |
- [DM4C-00166|dm4c|STEP-128] | `IRC-OPEN-13` | リスク受容権限 | リスク分類別の受容可能主体と委任規則
- [DM4C-00167|dm4c|STEP-162b] | `ISSUED_BY` | 証明書・認可 → 発行主体 | 発行権限の検証 |
- [DM4C-00168|dm4c|STEP-208] | `IV-DECISION` | 検証結果を受け入れる主体と権限の分離 |
- [DM4C-00169|dm4c|STEP-105] | `NMF-OPEN-16` | Freeze Authorization の正式な承認主体と委任規則 |
- [DM4C-00170|dm4c|STEP-194] | `OI-194-12` | Anchor Fork の正当性を裁定する主体 |
- [DM4C-00171|dm4c|STEP-195] | `OI-195-18` | `CLOSED_UNRESOLVED` の許可条件とリスク受容主体 |
- [DM4C-00172|dm4c|STEP-209] | `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |
- [DM4C-00173|dm4c|STEP-137] | `Orphaned Authorization` | 定義済みの Scope 内で、必要な所有主体・有効な Certificate・正当な Consumer Binding・承認済み依存関係のいずれかを解決できない Authorization |
- [DM4C-00175|dm4c|STEP-205] | `RECOVERY_ACCEPTANCE` | 権限ある主体による正式な受入 |
- [DM4C-00176|dm4c|STEP-33] | `RET-T-12` | 削除権限のない主体が削除を要求 | `DELETION_DENIED` |
- [DM4C-00177|dm4c|STEP-81] | `REVOKED` | 権限ある主体が有効性を取り消した | 過去の履歴消去 |
- [DM4C-00178|dm4c|STEP-125] | `REVOKED` | 権限を持つ失効主体の判断により、対象となる受理・信頼・認可の効力を取り消した状態
- [DM4C-00179|dm4c|STEP-84] | `Risk Acceptance` | 残留リスクを権限主体が明示的に受容する記録 |
- [DM4C-00180|dm4c|STEP-133] | `RLG-OPEN-13` | オートメーション再有効化の承認主体 | 権限・対象・許可期間 |
- [DM4C-00182|dm4c|STEP-151] | `S151-O09` | 義務再発の裁定主体 | 権限と責任範囲 |
- [DM4C-00183|dm4c|STEP-152] | `S152-T02` | 同一ジョブの並行 Claim | 競合を検出し、許可された実行主体を調停する
- [DM4C-00184|dm4c|STEP-42] | `SEC-T-02` | 認証済みだが権限のない主体 | 拒否 |
- [DM4C-00185|dm4c|STEP-173] | `TC-173-16` | 権限のない主体が Obligation を免除 | 免除を拒否 |
- [DM4C-00186|dm4c|STEP-43] | `THR-04` | Capability Scope の不備 | 権限昇格 | 対象主体・資源・操作の照合 |
- [DM4C-00187|dm4c|STEP-58] | `TRUST_REGISTRY` | 主体、Trust Anchor、Authority Assertion、Trust Assessment への参照 | 権限の独自付与、無条件の信頼認定 |
- [DM4C-00188|dm4c|STEP-155b] | AG-155-019 | 未解決事項 | 未解決事項が解消または権限ある主体により受容されている |
- [DM4C-00189|dm4c|STEP-168] | AG-168-08 | 実行主体とKernel Commit権限の分離が検証されている | 未検証 |
- [DM4C-00190|dm4c|STEP-177] | AG-177-02 | 権限検証 | 裁定主体の権限・範囲・有効期間が確認されている |
- [DM4C-00191|dm4c|STEP-110] | AOI-OPEN-18 | Schema と Validator の規則競合の裁定主体 | Normative Authority Contract |
- [DM4C-00192|dm4c|STEP-124] | Authority | 主体がその種類の主張を行う権限を持つ |
- [DM4C-00193|dm4c|STEP-60] | Authority | 実行主体、認可ポリシー、権限の有効性 |
- [DM4C-00194|dm4c|STEP-61] | Authorization Decision | 主体・操作・対象範囲に対する許可決定 |
- [DM4C-00195|dm4c|STEP-164] | Authorized Publisher | 許可された公開操作の実行主体 |
- [DM4C-00196|dm4c|STEP-88] | CCV-OPEN-01 | 失効伝播の最終的な規範権限主体 |
- [DM4C-00197|dm4c|STEP-160] | CERTIFIED | 所定の認証述語を満たし、権限ある主体が範囲限定の判定を確定した状態 |
- [DM4C-00198|dm4c|STEP-115] | Coverage Certificate | 指定された Claim と Policy Evaluation に基づき、権限ある主体が特定の範囲について認証したことを表す記録
- [DM4C-00199|dm4c|STEP-167] | D11 Authority | 権限・承認・委任 | 実行主体や承認者の欠落 |
- [DM4C-00200|dm4c|STEP-81] | DLC-T-01 | 権限のない主体が取消しを要求 | 要求と承認を区別し、権限不備を記録 |
- [DM4C-00202|dm4c|STEP-75] | DMS-OPEN-16 | 競合する正準履歴を裁定する主体と証拠基準は何か
- [DM4C-00203|dm4c|STEP-79] | DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか
- [DM4C-00204|dm4c|STEP-114] | Exception Authority | 指定された範囲の例外を承認できる権限主体 |
- [DM4C-00205|dm4c|STEP-159] | G-159-020 | 残余リスク・運用復帰条件・承認主体が明示されている | `NOT_VERIFIED` |
- [DM4C-00206|dm4c|STEP-164] | G-164-20 | 未解決事項・残留リスク・例外の裁定主体が明示されている |
- [DM4C-00207|dm4c|STEP-160] | INV-160-19 | LLM は提案主体であり、Kernel 以外に Canonical Commit 権限を与えてはならない
- [DM4C-00209|dm4c|STEP-161b] | Issuance | 権限ある主体が認証成果物を発行する行為 |
- [DM4C-00210|dm4c|STEP-142] | Issuer Authorization | 発行主体が当該 Certificate を発行する権限を持つこと |
- [DM4C-00211|dm4c|STEP-128, STEP-129] | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- [DM4C-00212|dm4c|STEP-125] | Kernel | Canonical Commit の唯一の実行主体 | 未承認判断のコミット |
- [DM4C-00213|dm4c|STEP-122] | Kernel | Canonical Commit の唯一の権限主体 | LLM 等への Commit 権限委譲 |
- [DM4C-00214|dm4c|STEP-121] | Kernel | Canonical Commit の唯一の権限主体 | 未承認の状態変更 |
- [DM4C-00215|dm4c|STEP-164] | Kernel | Canonical History への Commit を行う唯一の権限主体 |
- [DM4C-00216|dm4c|STEP-70] | LTA-OPEN-02 | 認定主体の権限、独立性、委任規則 |
- [DM4C-00217|dm4c|STEP-72] | LTC-INV-19 | LLM は競合の最終裁定者または Commit 主体にならない
- [DM4C-00218|dm4c|STEP-108] | NAC-T-07 | 権限主体の定義が欠落 | `AUTHORITY_GAP` 候補 |
- [DM4C-00220|dm4c|STEP-100] | NAE-OPEN-19 | Adoption と Freeze の独立した承認主体 | Authority Separation Policy |
- [DM4C-00221|dm4c|STEP-106] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- [DM4C-00222|dm4c|STEP-109] | NCI-RUN-OPEN-09 | 意味的重複を確定する主体 | 承認済み判定ポリシー |
- [DM4C-00223|dm4c|STEP-107] | NFA-INV-02 | 裁定主体の権限を検証できなければ確定裁定としない
- [DM4C-00226|dm4c|STEP-99] | NOT\_AUTHORIZED | 権限ある主体による承認が成立していない |
- [DM4C-00227|dm4c|STEP-144] | OI-144-003 | 発行権限 | Issuer の認可主体、委任範囲、取消し |
- [DM4C-00228|dm4c|STEP-146] | OI-146-016 | 外部状態と履歴の競合 | 信頼優先順位と裁定主体 |
- [DM4C-00229|dm4c|STEP-147] | OI-147-001 | Baseline の作成・受入れ主体 | 権限と責務境界 |
- [DM4C-00230|dm4c|STEP-147] | OI-147-019 | Stability Assessor の独立性 | Monitor・Executor・承認主体との分離 |
- [DM4C-00231|dm4c|STEP-153] | OI-153-08 | 条件付き運用の承認権限 | 承認主体、期限、停止条件 |
- [DM4C-00232|dm4c|STEP-155b] | OI-155-019 | 回復を承認する主体と権限は何か | 技術的検証と運用上の承認を分離 |
- [DM4C-00233|dm4c|STEP-159] | OI-159-020 | 修復完了から運用復帰までの承認・責任主体 |
- [DM4C-00234|dm4c|STEP-161b] | OI-161-05 | 失効の遡及効 | 許可主体、適用範囲、過去判定への影響 |
- [DM4C-00238|dm4c|STEP-167] | OI-167-10 | 除外承認 | 認可主体、理由、期限、再評価条件 |
- [DM4C-00240|dm4c|STEP-176] | OI-176-20 | 全体閉包を裁定する主体と Freeze 判定権限 |
- [DM4C-00242|dm4c|STEP-178] | OI-178-20 | Replay・Race Resolution・Withdrawal の承認主体と Freeze 条件 |
- [DM4C-00244|dm4c|STEP-183] | OI-183-03 | Policy の承認権限 | 承認主体・分離要件 |
- [DM4C-00245|dm4c|STEP-183] | OI-183-09 | 鍵管理主体 | Producer・監査系・管理系の権限分離 |
- [DM4C-00246|dm4c|STEP-185] | OI-185-03 | Certification の発行主体・権限委任モデル |
- [DM4C-00248|dm4c|STEP-192] | OI-192-18 | History と WAL の矛盾に対する裁定主体 |
- [DM4C-00249|dm4c|STEP-197] | OI-197-05 | 同一内容の異なる ID を裁定する主体と基準は確定しているか
- [DM4C-00250|dm4c|STEP-197] | OI-197-12 | 競合の暫定措置を決定する権限主体は確定しているか
- [DM4C-00251|dm4c|STEP-197] | OI-197-16 | Baseline の承認と Registry の正式発効を同じ主体が行えるか
- [DM4C-00252|dm4c|STEP-198] | OI-198-20 | Bootstrap Validation の独立裁定主体と正式な受入経路は確定しているか
- [DM4C-00253|dm4c|STEP-204] | OI-204-13 | テスト実行主体と検証主体の分離 | 実際の権限・アクセス制御 |
- [DM4C-00255|dm4c|STEP-210] | OI-210-09 | Decision Supersession の権限 | 対象 Scope と許可主体 |
- [DM4C-00256|dm4c|STEP-211] | OI-211-01 | Rollout Authorization の正式な権限主体 | 権限モデル |
- [DM4C-00257|dm4c|STEP-211] | OI-211-07 | Stop Threshold の決定主体 | Profile と変更権限 |
- [DM4C-00258|dm4c|STEP-218a] | OI-218-17 | Closure Report の正式な採択・承認主体 |
- [DM4C-00259|dm4c|STEP-90] | ORA-OPEN-01 | 再開認可の最終権限主体 |
- [DM4C-00260|dm4c|STEP-90] | ORA-T-01 | 権限のない主体が再開を要求 | 要求を拒否または保留する |
- [DM4C-00261|dm4c|STEP-114] | Policy Authority | Policy を制定・承認・改訂・失効させる権限主体 |
- [DM4C-00262|dm4c|STEP-69] | PSM-OPEN-13 | 縮退解除の承認主体と必要な独立性 |
- [DM4C-00263|dm4c|STEP-68] | RER-OPEN-14 | 再開許可後の条件失効を検出する責任主体と監視周期 |
- [DM4C-00264|dm4c|STEP-161b] | RT-161-20 | 権限ある主体による再評価要求 | 要求の権限・対象範囲を検証 |
- [DM4C-00265|dm4c|STEP-177] | ST-177-01 | 権限のない裁定主体による承認 | 拒否 |
- [DM4C-00267|dm4c|STEP-177] | STI-177-07 | 権限不明・失効・範囲外の主体は承認できない
- [DM4C-00268|dm4c|STEP-160] | T-160-14 | 権限のない主体が免除を承認 | 免除を受理しない |
- [DM4C-00269|dm4c|STEP-145] | T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |
- [DM4C-00270|dm4c|STEP-198] | Trust / Key Lifecycle | 署名・主体・権限・取消しの検証 | `NOT_VERIFIED` |
- [DM4C-00271|dm4c|STEP-111] | VCC-OPEN-17 | Validator の適合性を裁定する主体 | Normative Authority Contract |
- [DM4C-00272|dm4c|STEP-80] | VDL-OPEN-16 | 独立監査の要件と監査主体の選任・権限をどう定義するか
- [DM4C-00273|dm4c|STEP-80] | VDL-T-16 | 被監査主体が監査証拠を削除しようとする | 権限境界で拒否または検知 |
- [DM4C-00274|dm4c|STEP-125] | 権限 | 実行主体・Capability・リソースへの権限が有効
- [DM4C-00277|dm4c|STEP-215] これらの未解決事項に対し、本ドラフトは具体値や権限主体を推測で割り当てない
- [DM4C-00281|dm4c|STEP-109] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM4C-00288|dm4c|STEP-154b] リスクスコアを用いる場合、スコア算出規則、入力、バージョン、閾値、承認主体を記録する
- [DM4C-00289|dm4c|STEP-68] リスク評価を行う主体、受容を承認する主体、実際の再開を許可する主体は、論理上区別する
- [DM4C-00291|dm4c|STEP-217] 一人の主体が複数の責務を担えるかどうかは、本ドラフトから推測しない。分離例外を認める場合は、その権限・条件・補完統制を明示する必要がある
- [DM4C-00292|dm4c|STEP-128] 不一致を無視してゲートを通過させる場合は、適用ポリシーにその許容条件が明示され、必要な権限主体による承認が記録されていなければならない
- [DM4C-00294|dm4c|STEP-42] 主体が存在すること、認証に成功すること、Capability を保有することのいずれも、単独では Commit を許可しない
- [DM4C-00297|dm4c|STEP-136] 個別 Consumer に `CONVERGED_WITH_APPROVED_CONSTRAINTS` を認める場合、その制約は Scope、対象操作、期間、補完制御、承認主体、失効条件を明示する
- [DM4C-00298|dm4c|STEP-81] 再評価が成功しても、新しい認可が自動的に付与されるわけではない。認可主体、権限、条件、期間、対象スコープは改めて検証する
- [DM4C-00304|dm4c|STEP-25] 単一 Kernel がすべての Commit を直列化する場合と、複数の独立した書込み主体を許可する場合では、必要な因果・順序契約が異なります。後者を採用する場合は、競合解決方式を別途定義する必要があります
- [DM4C-00309|dm4c|STEP-75] 同じネットワークアドレスに再接続したことだけでは、以前のプロセスと同一の権限主体であると判定しない
- [DM4C-00311|dm4c|STEP-185] 同一主体による複数権限の兼任を許す場合、その範囲と補完統制を明示する。単にロール名を分けるだけでは、実効的な職務分離の証明にならない
- [DM4C-00312|dm4c|STEP-112] 同一主体による複数責務の兼務可否は、別途承認された権限ポリシーに従う。分離が要求される場合、その分離が未確認であれば承認済みとして扱わない
- [DM4C-00313|dm4c|STEP-213] 境界ごとに、生成主体、転送主体、保存主体、検証主体、権限、失敗モードを区別する
- [DM4C-00314|dm4c|STEP-87] 変更イベントの完全性・出所・発行主体・権限・適用範囲を検証する
- [DM4C-00315|dm4c|STEP-94] 変更時には、旧版と新版のダイジェスト、変更理由、承認主体、影響対象、実行中ステージ、未完了操作、証明書・認可への影響、再評価結果を記録する
- [DM4C-00320|dm4c|STEP-28] 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験
- [DM4C-00323|dm4c|STEP-138] 実際の主体・権限名は実装上の Registry で確定する。上表は責務境界の提案であり、現行実装の存在を意味しない
- [DM4C-00324|dm4c|STEP-196] 実際の権限主体、委任規則、署名要件は別途確定が必要である。上表は責務の論理的分離を定義するもので、既存システムに当該ロールが実装されていることを示さない
- [DM4C-00329|dm4c|STEP-198] 必要な検証プロファイルが不明、署名鍵の信頼状態が不明、発行主体の権限根拠が欠落、あるいは取消し状態を確認できない場合、該当次元を成功と推定しない
- [DM4C-00330|dm4c|STEP-100] 採用認可は、対象範囲、実行主体、許可された操作、適用ポリシーに拘束される
- [DM4C-00336|dm4c|STEP-28] 未解決：実際の主体・権限モデル、承認者の信頼根拠、ポリシー失効・再評価規則、トランザクション状態機械との統合、監査証跡の永続化契約
- [DM4C-00337|dm4c|STEP-26] 未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界
- [DM4C-00338|dm4c|STEP-75] 本契約では、`SPLIT_BRAIN` を、排他的な権限スコープにおいて、相互に両立しない複数の主体が同時に有効な権限を行使できる状態、またはその状態が発生したと判断するための証拠が存在する状態として扱う候補を提案する
- [DM4C-00339|dm4c|STEP-208] 本契約の中心原則は、Reconciliation の結果をその実行主体の自己申告だけで承認せず、独立性・比較網羅性・Integrity・Authority・Durability・依存証拠の再検証を分離して証明することにある
- [DM4C-00340|dm4c|STEP-214] 本契約の目的は、検出された異常を、証拠に基づいて適切な管理対象へ分類し、権限のある主体が、明示された Scope と条件の範囲内で対応できるようにすることである
- [DM4C-00344|dm4c|STEP-75] 権限を要求する主体、権限を決定する主体、fencing を適用する主体、結果を監査する主体の責務を区別する
- [DM4C-00345|dm4c|STEP-152] 次のいずれかに該当する場合、ポリシーに従って人間または権限を持つ裁定主体へエスカレーションする
- [DM4C-00346|dm4c|STEP-166] 正当な Scope 変更が必要な場合は、新しい Scope Version を作成し、変更理由・差分・承認主体・影響する既存結果を記録する
- [DM4C-00349|dm4c|STEP-115] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM4C-00352|dm4c|STEP-215] 独立性の程度、検証者の権限、共有依存関係、同一故障ドメイン、信頼基点を記録する。実行主体と検証主体が完全に分離されていない場合、その制約を明示する
- [DM4C-00354|dm4c|STEP-154b] 監視を停止または縮退する場合、対象スコープ、理由、開始時刻、承認主体、代替制御、許容期間、再開条件を記録する
- [DM4C-00357|dm4c|STEP-142] 署名の暗号学的検証成功だけでは、発行主体の権限、Certificate の適用範囲、最新性、意味的正当性を証明しない
- [DM4C-00360|dm4c|STEP-147] 自動 Safe-State 遷移を許容する場合、対象トリガー、許可操作、優先順位、認可主体、競合処理、失敗時の扱いが事前に定義されていなければならない
- [DM4C-00362|dm4c|STEP-207] 裁定結果には、適用範囲、根拠、制約、裁定主体、使用した契約版、残留リスクを含める
- [DM4C-00363|dm4c|STEP-124] 裁定規則が存在しない場合、矛盾を `RECONCILIATION_CONFLICTED` として保持し、権限ある主体へエスカレーションする
- [DM4C-00367|dm4c|STEP-174] 認可の状態を取得できない場合、ガードは認可が有効であると仮定してはなりません。安全に操作を継続できない場合は、対象操作を制限し、権限ある判断主体へエスカレーションします
- [DM4C-00368|dm4c|STEP-175] 認可の発行は、権限ある主体による判断です。自動評価は判定候補を作成できますが、正式な発行権限がポリシーで明示されていない限り、認可を生成してはなりません
- [DM4C-00370|dm4c|STEP-113] 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う
- [DM4C-00374|dm4c|STEP-153] 重大度は単なるスコアではない。重大度の変更は、根拠と承認主体を伴う監査イベントとして記録する
- [DM4C-00375|dm4c|STEP-193] 隔離解除には、明示的な解除条件、検証証拠、裁定主体、対象範囲、使用した Profile Version を必要とする
- [DM4C-00068|dm5|STEP-128] 6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる
- [DM4C-00139|dm5|STEP-160, STEP-161b] | `authority_matrix.md` | 主体別の権限境界 |
- [DM4C-00144|dm5|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ
- [DM4C-00163|dm5|STEP-181] | `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |
- [DM4C-00172|dm5|STEP-209] | `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |
- [DM4C-00203|dm5|STEP-79] | DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか
- [DM4C-00269|dm5|STEP-145] | T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |
- [DM4C-00273|dm5|STEP-80] | VDL-T-16 | 被監査主体が監査証拠を削除しようとする | 権限境界で拒否または検知 |
- [DM4C-00320|dm5|STEP-28] 定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験
- [DM4C-00337|dm5|STEP-26] 未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界

### ENT-228 実行主体 [A4 Execution Authority]
- [DM4C-00017|dm4c|STEP-197] * Bootstrap の実行主体には、Bootstrap だけを根拠とする Canonical History の書込み権限を与えない
- [DM4C-00037|dm4c|STEP-125] * 実行主体・Capability・対象リソースの権限評価
- [DM4C-00042|dm4c|STEP-84] * 権限ゲート: 承認主体、評価主体、実行主体の権限が分離されているか
- [DM4C-00046|dm4c|STEP-153] * 監査者、承認者、Commit 実行主体の責任を明示する
- [DM4C-00109|dm4c|STEP-181] Leaseの存在は、実行主体が現時点でも排他的権限を持つことを無条件に保証しない
- [DM4C-00122|dm4c|STEP-158] Repair Proposal の承認と実行主体の分離
- [DM4C-00141|dm4c|STEP-85] | `AUTHORITY_VALIDATOR` | 要求・対象・実行主体の権限検証 | 実行結果を捏造できない |
- [DM4C-00163|dm4c|STEP-181] | `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |
- [DM4C-00183|dm4c|STEP-152] | `S152-T02` | 同一ジョブの並行 Claim | 競合を検出し、許可された実行主体を調停する
- [DM4C-00189|dm4c|STEP-168] | AG-168-08 | 実行主体とKernel Commit権限の分離が検証されている | 未検証 |
- [DM4C-00193|dm4c|STEP-60] | Authority | 実行主体、認可ポリシー、権限の有効性 |
- [DM4C-00195|dm4c|STEP-164] | Authorized Publisher | 許可された公開操作の実行主体 |
- [DM4C-00199|dm4c|STEP-167] | D11 Authority | 権限・承認・委任 | 実行主体や承認者の欠落 |
- [DM4C-00212|dm4c|STEP-125] | Kernel | Canonical Commit の唯一の実行主体 | 未承認判断のコミット |
- [DM4C-00253|dm4c|STEP-204] | OI-204-13 | テスト実行主体と検証主体の分離 | 実際の権限・アクセス制御 |
- [DM4C-00274|dm4c|STEP-125] | 権限 | 実行主体・Capability・リソースへの権限が有効
- [DM4C-00281|dm4c|STEP-109] ただし、ダイジェストだけでは、作成者の真正性、実行主体の権限、時刻の信頼性、対象ファイルの規範的権威は証明されない。必要な場合は署名、信頼できる時刻証拠、権限記録、独立検証を別途要求する
- [DM4C-00330|dm4c|STEP-100] 採用認可は、対象範囲、実行主体、許可された操作、適用ポリシーに拘束される
- [DM4C-00339|dm4c|STEP-208] 本契約の中心原則は、Reconciliation の結果をその実行主体の自己申告だけで承認せず、独立性・比較網羅性・Integrity・Authority・Durability・依存証拠の再検証を分離して証明することにある
- [DM4C-00349|dm4c|STEP-115] 状態遷移には、遷移元、遷移先、イベント種別、実行主体、権限証拠、前提条件、実行結果、Canonical History 上の位置を結び付ける
- [DM4C-00352|dm4c|STEP-215] 独立性の程度、検証者の権限、共有依存関係、同一故障ドメイン、信頼基点を記録する。実行主体と検証主体が完全に分離されていない場合、その制約を明示する
- [DM4C-00163|dm5|STEP-181] | `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |

### ENT-229 検証者 [A2 Validation Authority]
- [DM4C-00057|dm4c|STEP-56] 2. 独立性は、検証者、実装、方法、入力ソース、権限、共有依存関係等に照らして評価する
- [DM4C-00174|dm4c|STEP-130] | `OSC-OPEN-19` | 独立検証の必須条件 | 分離要件と検証者の権限 |
- [DM4C-00181|dm4c|STEP-129] | `RSC-OPEN-19` | 検証者の独立性 | 独立検証が必須となる対象と権限要件
- [DM4C-00254|dm4c|STEP-205] | OI-205-16 | RTO / RPO の測定結果に対する独立レビュー方法 | 検証者の権限と分離 |
- [DM4C-00327|dm4c|STEP-128] 役割の兼任は、承認済みポリシーが明示的に許可する場合に限る。兼任しても、操作実行者と独立検証者を同一の未検証自己申告として扱ってはならない
- [DM4C-00352|dm4c|STEP-215] 独立性の程度、検証者の権限、共有依存関係、同一故障ドメイン、信頼基点を記録する。実行主体と検証主体が完全に分離されていない場合、その制約を明示する

### ENT-230 管理者 [A6 Undefined]
- [DM4C-00023|dm4c|STEP-186] * Fleet 内の合意、管理者の承認、署名の有効性のいずれも、単独では Canonical Commit の代替にならない
- [DM4C-00351|dm4c|STEP-155b] 独立した機構が複数存在しても、同じ設定、同じ資格情報、同じ電源・ホスト、同じ時刻源、同じネットワーク、同じ管理者権限に依存する場合、完全な独立性は成立しない可能性がある

### ENT-231 裁定者 [A3 Review Authority]
- [DM4C-00015|dm4c|STEP-57] * Acceptance の裁定者が実際に適切な判断をしたこと
- [DM4C-00074|dm4c|STEP-195] 8. 裁定者と独立レビューの有無
- [DM4C-00114|dm4c|STEP-174] OI-174-19: 停止後の再開に必要な独立裁定者・承認者の要件
- [DM4C-00217|dm4c|STEP-72] | LTC-INV-19 | LLM は競合の最終裁定者または Commit 主体にならない
- [DM4C-00224|dm4c|STEP-107] | NFA-OPEN-01 | 裁定者の資格・役割・委任範囲 |
- [DM4C-00225|dm4c|STEP-107] | NFA-T-02 | 裁定者の権限不明 | 裁定を確定しない |
- [DM4C-00235|dm4c|STEP-161b] | OI-161-06 | 失効判定の独立性 | 発行者・裁定者・失効承認者の分離条件 |
- [DM4C-00236|dm4c|STEP-161b] | OI-161-17 | Trigger Closure の独立検証 | 閉包裁定者と検証系の分離 |
- [DM4C-00237|dm4c|STEP-167] | OI-167-07 | 意味的Ground Truth | 裁定者、証拠、版管理 |
- [DM4C-00239|dm4c|STEP-168] | OI-168-01 | Finding裁定の権限モデル | 裁定者、承認者、異議申立ての分離 |
- [DM4C-00241|dm4c|STEP-177] | OI-177-05 | 裁定者・承認者・実行者の職務分離 |
- [DM4C-00247|dm4c|STEP-185] | OI-185-13 | 裁定者の独立性と異議申立て手続き |

### AUT-021 承認主体 [A3 Review Authority]
- [DM4C-00042|dm4c|STEP-84] * 権限ゲート: 承認主体、評価主体、実行主体の権限が分離されているか
- [DM4C-00065|dm4c|STEP-183] 4. 承認主体・承認証拠・有効期間・検証プロファイルを追跡可能にする
- [DM4C-00068|dm4c|STEP-128] 6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる
- [DM4C-00091|dm4c|STEP-51] Authority Verification は、承認主体・承認記録・適用範囲・有効期間・ソース同一性など、別途定義された証拠に基づいて実施する
- [DM4C-00112|dm4c|STEP-61] OCM-OPEN-04  Capability Matrix の承認主体と有効化条件
- [DM4C-00126|dm4c|STEP-60] RRA-OPEN-01  Recovery Acceptance Policy の規範的な承認主体
- [DM4C-00132|dm4c|STEP-124] Trust Policy の発行・改訂・承認主体は明示されなければならない
- [DM4C-00138|dm4c|STEP-112] | `ATF-OPEN-05` | Fixture の承認主体と責務分離要件 |
- [DM4C-00164|dm4c|STEP-55] | `FLC-T-06` | 承認主体の権限が不明 | 実行をブロック |
- [DM4C-00169|dm4c|STEP-105] | `NMF-OPEN-16` | Freeze Authorization の正式な承認主体と委任規則 |
- [DM4C-00172|dm4c|STEP-209] | `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |
- [DM4C-00180|dm4c|STEP-133] | `RLG-OPEN-13` | オートメーション再有効化の承認主体 | 権限・対象・許可期間 |
- [DM4C-00205|dm4c|STEP-159] | G-159-020 | 残余リスク・運用復帰条件・承認主体が明示されている | `NOT_VERIFIED` |
- [DM4C-00220|dm4c|STEP-100] | NAE-OPEN-19 | Adoption と Freeze の独立した承認主体 | Authority Separation Policy |
- [DM4C-00230|dm4c|STEP-147] | OI-147-019 | Stability Assessor の独立性 | Monitor・Executor・承認主体との分離 |
- [DM4C-00231|dm4c|STEP-153] | OI-153-08 | 条件付き運用の承認権限 | 承認主体、期限、停止条件 |
- [DM4C-00242|dm4c|STEP-178] | OI-178-20 | Replay・Race Resolution・Withdrawal の承認主体と Freeze 条件 |
- [DM4C-00244|dm4c|STEP-183] | OI-183-03 | Policy の承認権限 | 承認主体・分離要件 |
- [DM4C-00258|dm4c|STEP-218a] | OI-218-17 | Closure Report の正式な採択・承認主体 |
- [DM4C-00262|dm4c|STEP-69] | PSM-OPEN-13 | 縮退解除の承認主体と必要な独立性 |
- [DM4C-00288|dm4c|STEP-154b] リスクスコアを用いる場合、スコア算出規則、入力、バージョン、閾値、承認主体を記録する
- [DM4C-00297|dm4c|STEP-136] 個別 Consumer に `CONVERGED_WITH_APPROVED_CONSTRAINTS` を認める場合、その制約は Scope、対象操作、期間、補完制御、承認主体、失効条件を明示する
- [DM4C-00315|dm4c|STEP-94] 変更時には、旧版と新版のダイジェスト、変更理由、承認主体、影響対象、実行中ステージ、未完了操作、証明書・認可への影響、再評価結果を記録する
- [DM4C-00346|dm4c|STEP-166] 正当な Scope 変更が必要な場合は、新しい Scope Version を作成し、変更理由・差分・承認主体・影響する既存結果を記録する
- [DM4C-00354|dm4c|STEP-154b] 監視を停止または縮退する場合、対象スコープ、理由、開始時刻、承認主体、代替制御、許容期間、再開条件を記録する
- [DM4C-00374|dm4c|STEP-153] 重大度は単なるスコアではない。重大度の変更は、根拠と承認主体を伴う監査イベントとして記録する
- [DM4C-00068|dm5|STEP-128] 6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる
- [DM4C-00172|dm5|STEP-209] | `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |

### AUT-022 承認者 [A3 Review Authority]
- [DM4C-00046|dm4c|STEP-153] * 監査者、承認者、Commit 実行主体の責任を明示する
- [DM4C-00114|dm4c|STEP-174] OI-174-19: 停止後の再開に必要な独立裁定者・承認者の要件
- [DM4C-00199|dm4c|STEP-167] | D11 Authority | 権限・承認・委任 | 実行主体や承認者の欠落 |
- [DM4C-00235|dm4c|STEP-161b] | OI-161-06 | 失効判定の独立性 | 発行者・裁定者・失効承認者の分離条件 |
- [DM4C-00239|dm4c|STEP-168] | OI-168-01 | Finding裁定の権限モデル | 裁定者、承認者、異議申立ての分離 |
- [DM4C-00241|dm4c|STEP-177] | OI-177-05 | 裁定者・承認者・実行者の職務分離 |
- [DM4C-00336|dm4c|STEP-28] 未解決：実際の主体・権限モデル、承認者の信頼根拠、ポリシー失効・再評価規則、トランザクション状態機械との統合、監査証跡の永続化契約

### AUT-023 評価主体 [A6 Undefined]
- [DM4C-00042|dm4c|STEP-84] * 権限ゲート: 承認主体、評価主体、実行主体の権限が分離されているか

### AUT-024 報告主体 [A6 Undefined]
- [DM4C-00143|dm4c|STEP-143] | `CCC-ART-03` | Report Authentication Contract | 報告主体の真正性・権限
- [DM4C-00144|dm4c|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ
- [DM4C-00144|dm5|STEP-143] | `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ

### AUT-025 発行主体 [A6 Undefined]
- [DM4C-00016|dm4c|STEP-142] * Authorization: 発行主体の権限
- [DM4C-00019|dm4c|STEP-140] * Certificate 発行主体と認可主体の権限分離
- [DM4C-00024|dm4c|STEP-124] * G-B — Producer Authority: 発行主体の権限が Claim Type と Scope に結び付いている
- [DM4C-00029|dm4c|STEP-162b] * ORPHANED AUTHORIZATION: 有効な根拠、対象、発行主体、権限範囲またはライフサイクル接続を確認できない認可記録
- [DM4C-00052|dm4c|STEP-124] * 証拠の Digest が一致しても、発行主体の権限や主張の真実性が自動的に成立するわけではない
- [DM4C-00093|dm4c|STEP-198] Authority — 発行主体が対象の採用行為を実行する権限を持つか
- [DM4C-00151|dm4c|STEP-127] | `CRP-INV-08` | 署名の有効性と発行主体の権限を別々に検証する
- [DM4C-00154|dm4c|STEP-127] | `CRP-T-06` | ACK の署名は有効だが、発行主体の権限がない
- [DM4C-00167|dm4c|STEP-162b] | `ISSUED_BY` | 証明書・認可 → 発行主体 | 発行権限の検証 |
- [DM4C-00210|dm4c|STEP-142] | Issuer Authorization | 発行主体が当該 Certificate を発行する権限を持つこと |
- [DM4C-00246|dm4c|STEP-185] | OI-185-03 | Certification の発行主体・権限委任モデル |
- [DM4C-00314|dm4c|STEP-87] 変更イベントの完全性・出所・発行主体・権限・適用範囲を検証する
- [DM4C-00329|dm4c|STEP-198] 必要な検証プロファイルが不明、署名鍵の信頼状態が不明、発行主体の権限根拠が欠落、あるいは取消し状態を確認できない場合、該当次元を成功と推定しない
- [DM4C-00357|dm4c|STEP-142] 署名の暗号学的検証成功だけでは、発行主体の権限、Certificate の適用範囲、最新性、意味的正当性を証明しない

### AUT-026 認可主体 [A6 Undefined]
- [DM4C-00019|dm4c|STEP-140] * Certificate 発行主体と認可主体の権限分離
- [DM4C-00051|dm4c|STEP-81] * 要求主体と認可主体の権限が対象スコープに対して有効である
- [DM4C-00071|dm4c|STEP-60] 6. 認可主体、権限ポリシー、有効期間、失効条件の参照可能性
- [DM4C-00156|dm4c|STEP-118] | `DR-09_AUTHORITY_DRIFT` | 認可主体・権限・委任の変化 |
- [DM4C-00227|dm4c|STEP-144] | OI-144-003 | 発行権限 | Issuer の認可主体、委任範囲、取消し |
- [DM4C-00238|dm4c|STEP-167] | OI-167-10 | 除外承認 | 認可主体、理由、期限、再評価条件 |
- [DM4C-00269|dm4c|STEP-145] | T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |
- [DM4C-00298|dm4c|STEP-81] 再評価が成功しても、新しい認可が自動的に付与されるわけではない。認可主体、権限、条件、期間、対象スコープは改めて検証する
- [DM4C-00360|dm4c|STEP-147] 自動 Safe-State 遷移を許容する場合、対象トリガー、許可操作、優先順位、認可主体、競合処理、失敗時の扱いが事前に定義されていなければならない
- [DM4C-00269|dm5|STEP-145] | T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |

### AUT-027 監査者 [A3 Review Authority]
- [DM4C-00046|dm4c|STEP-153] * 監査者、承認者、Commit 実行主体の責任を明示する

### AUT-028 ADJUDICATOR [A3 Review Authority]
- [DM4C-00006|dm4c|STEP-185] * `ADJUDICATOR`: 差異の原因・影響・処置を評価する権限主体または承認済み手続き

### AUT-029 裁定主体 [A3 Review Authority]
- [DM4C-00005|dm4c|STEP-177] * `ADJUDICATION` は、権限を持つ裁定主体が判断を確定する
- [DM4C-00010|dm4c|STEP-168] * `OUT_OF_AUTHORITY`：裁定主体の権限範囲を超えている
- [DM4C-00084|dm4c|STEP-123] `RECOVERY_COMPLETED_WITH_LIMITATIONS` は、未解決事項が存在しないという意味ではない。許容された制限、未解決事項、残留リスク、裁定主体を明示する必要がある
- [DM4C-00113|dm4c|STEP-174] OI-174-06: 停止要求の優先順位が競合した場合の裁定主体
- [DM4C-00155|dm4c|STEP-84] | `DIP-OPEN-06` | ポリシー競合解決 | 優先順位、同順位競合、裁定主体 |
- [DM4C-00161|dm4c|STEP-86] | `ECL-OPEN-15` | 外部状態との不一致 | 照合責任、裁定主体、未解決時の制限 |
- [DM4C-00182|dm4c|STEP-151] | `S151-O09` | 義務再発の裁定主体 | 権限と責任範囲 |
- [DM4C-00190|dm4c|STEP-177] | AG-177-02 | 権限検証 | 裁定主体の権限・範囲・有効期間が確認されている |
- [DM4C-00191|dm4c|STEP-110] | AOI-OPEN-18 | Schema と Validator の規則競合の裁定主体 | Normative Authority Contract |
- [DM4C-00206|dm4c|STEP-164] | G-164-20 | 未解決事項・残留リスク・例外の裁定主体が明示されている |
- [DM4C-00221|dm4c|STEP-106] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- [DM4C-00223|dm4c|STEP-107] | NFA-INV-02 | 裁定主体の権限を検証できなければ確定裁定としない
- [DM4C-00228|dm4c|STEP-146] | OI-146-016 | 外部状態と履歴の競合 | 信頼優先順位と裁定主体 |
- [DM4C-00248|dm4c|STEP-192] | OI-192-18 | History と WAL の矛盾に対する裁定主体 |
- [DM4C-00252|dm4c|STEP-198] | OI-198-20 | Bootstrap Validation の独立裁定主体と正式な受入経路は確定しているか
- [DM4C-00265|dm4c|STEP-177] | ST-177-01 | 権限のない裁定主体による承認 | 拒否 |
- [DM4C-00345|dm4c|STEP-152] 次のいずれかに該当する場合、ポリシーに従って人間または権限を持つ裁定主体へエスカレーションする
- [DM4C-00362|dm4c|STEP-207] 裁定結果には、適用範囲、根拠、制約、裁定主体、使用した契約版、残留リスクを含める
- [DM4C-00375|dm4c|STEP-193] 隔離解除には、明示的な解除条件、検証証拠、裁定主体、対象範囲、使用した Profile Version を必要とする

### AUT-030 Issuer [A6 Undefined]
- [DM4C-00210|dm4c|STEP-142] | Issuer Authorization | 発行主体が当該 Certificate を発行する権限を持つこと |
- [DM4C-00227|dm4c|STEP-144] | OI-144-003 | 発行権限 | Issuer の認可主体、委任範囲、取消し |

### AUT-031 Authorized Publisher [A4 Execution Authority]
- [DM4C-00195|dm4c|STEP-164] | Authorized Publisher | 許可された公開操作の実行主体 |

### AUT-033 Kernel [A1 Root Authority]
- [DM4C-00025|dm4c|STEP-84] * Kernel の正規コミット権限を他主体へ移すこと
- [DM4C-00026|dm4c|STEP-153] * Kernel は、正式な Commit の唯一の権限主体である
- [DM4C-00107|dm4c|STEP-64] Kernel                \= 正規履歴への Commit の唯一の権限主体
- [DM4C-00134|dm4c|STEP-122] | `ADL-INV-01` | Canonical Commit の唯一の権限主体は Kernel である
- [DM4C-00189|dm4c|STEP-168] | AG-168-08 | 実行主体とKernel Commit権限の分離が検証されている | 未検証 |
- [DM4C-00207|dm4c|STEP-160] | INV-160-19 | LLM は提案主体であり、Kernel 以外に Canonical Commit 権限を与えてはならない
- [DM4C-00211|dm4c|STEP-128, STEP-129] | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- [DM4C-00212|dm4c|STEP-125] | Kernel | Canonical Commit の唯一の実行主体 | 未承認判断のコミット |
- [DM4C-00213|dm4c|STEP-122] | Kernel | Canonical Commit の唯一の権限主体 | LLM 等への Commit 権限委譲 |
- [DM4C-00214|dm4c|STEP-121] | Kernel | Canonical Commit の唯一の権限主体 | 未承認の状態変更 |
- [DM4C-00215|dm4c|STEP-164] | Kernel | Canonical History への Commit を行う唯一の権限主体 |
- [DM4C-00304|dm4c|STEP-25] 単一 Kernel がすべての Commit を直列化する場合と、複数の独立した書込み主体を許可する場合では、必要な因果・順序契約が異なります。後者を採用する場合は、競合解決方式を別途定義する必要があります

### AUT-034 権限主体 [A6 Undefined]
- [DM4C-00006|dm4c|STEP-185] * `ADJUDICATOR`: 差異の原因・影響・処置を評価する権限主体または承認済み手続き
- [DM4C-00007|dm4c|STEP-84] * `APPROVED` は、所定の権限主体が承認した状態を示す
- [DM4C-00026|dm4c|STEP-153] * Kernel は、正式な Commit の唯一の権限主体である
- [DM4C-00027|dm4c|STEP-66] * LLM を認可判断または強制制御の権限主体にすること
- [DM4C-00033|dm4c|STEP-81] * 取消し・失効・無効化の権限主体やポリシーの最終決定
- [DM4C-00043|dm4c|STEP-128] * 権限主体またはポリシー版を検証できない
- [DM4C-00044|dm4c|STEP-128] * 残留リスクを受容する権限主体の確定
- [DM4C-00045|dm4c|STEP-128] * 残留リスクを受容できる権限主体
- [DM4C-00048|dm4c|STEP-129] * 裁定には、根拠、権限主体、ポリシー版、影響範囲および再検証対象を記録する
- [DM4C-00050|dm4c|STEP-81] * 要求主体、権限主体、適用ポリシー
- [DM4C-00090|dm4c|STEP-65] ADL-OPEN-02  状態遷移を許可する権限主体
- [DM4C-00096|dm4c|STEP-209] Closure Decision が正規の権限主体によって記録されている
- [DM4C-00099|dm4c|STEP-114] CPG-INV-11 — Exception Authority: 例外は指定された権限主体の承認を必要とする
- [DM4C-00100|dm4c|STEP-62] CRO-OPEN-07  承認・有効化・停止・失効の権限主体
- [DM4C-00107|dm4c|STEP-64] Kernel                \= 正規履歴への Commit の唯一の権限主体
- [DM4C-00115|dm4c|STEP-175] OI-175-03: 同一識別子の矛盾を裁定する正式な権限主体
- [DM4C-00119|dm4c|STEP-216] Readinessは、Acceptance Decisionを行う権限主体に対する準備完了の評価であり、Acceptanceの付与ではない
- [DM4C-00127|dm4c|STEP-166] Sealing の権限主体と改訂承認規則
- [DM4C-00134|dm4c|STEP-122] | `ADL-INV-01` | Canonical Commit の唯一の権限主体は Kernel である
- [DM4C-00142|dm4c|STEP-162b] | `AUTHORITY` | 権限主体・権限レジストリ上の識別対象 |
- [DM4C-00152|dm4c|STEP-127] | `CRP-OPEN-01` | Certificate Registry の正本 | 証明書状態の SSOT と権限主体
- [DM4C-00179|dm4c|STEP-84] | `Risk Acceptance` | 残留リスクを権限主体が明示的に受容する記録 |
- [DM4C-00196|dm4c|STEP-88] | CCV-OPEN-01 | 失効伝播の最終的な規範権限主体 |
- [DM4C-00203|dm4c|STEP-79] | DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか
- [DM4C-00204|dm4c|STEP-114] | Exception Authority | 指定された範囲の例外を承認できる権限主体 |
- [DM4C-00211|dm4c|STEP-128, STEP-129] | Kernel Commit Authority | Canonical History への変更を確定する唯一の権限主体
- [DM4C-00213|dm4c|STEP-122] | Kernel | Canonical Commit の唯一の権限主体 | LLM 等への Commit 権限委譲 |
- [DM4C-00214|dm4c|STEP-121] | Kernel | Canonical Commit の唯一の権限主体 | 未承認の状態変更 |
- [DM4C-00215|dm4c|STEP-164] | Kernel | Canonical History への Commit を行う唯一の権限主体 |
- [DM4C-00218|dm4c|STEP-108] | NAC-T-07 | 権限主体の定義が欠落 | `AUTHORITY_GAP` 候補 |
- [DM4C-00250|dm4c|STEP-197] | OI-197-12 | 競合の暫定措置を決定する権限主体は確定しているか
- [DM4C-00256|dm4c|STEP-211] | OI-211-01 | Rollout Authorization の正式な権限主体 | 権限モデル |
- [DM4C-00259|dm4c|STEP-90] | ORA-OPEN-01 | 再開認可の最終権限主体 |
- [DM4C-00261|dm4c|STEP-114] | Policy Authority | Policy を制定・承認・改訂・失効させる権限主体 |
- [DM4C-00277|dm4c|STEP-215] これらの未解決事項に対し、本ドラフトは具体値や権限主体を推測で割り当てない
- [DM4C-00292|dm4c|STEP-128] 不一致を無視してゲートを通過させる場合は、適用ポリシーにその許容条件が明示され、必要な権限主体による承認が記録されていなければならない
- [DM4C-00309|dm4c|STEP-75] 同じネットワークアドレスに再接続したことだけでは、以前のプロセスと同一の権限主体であると判定しない
- [DM4C-00324|dm4c|STEP-196] 実際の権限主体、委任規則、署名要件は別途確定が必要である。上表は責務の論理的分離を定義するもので、既存システムに当該ロールが実装されていることを示さない
- [DM4C-00337|dm4c|STEP-26] 未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界
- [DM4C-00203|dm5|STEP-79] | DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか
- [DM4C-00337|dm5|STEP-26] 未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界

