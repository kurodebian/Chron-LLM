# DM15 — Governance Policy 復元・裁定報告

対象コーパス: md_sheets/*.md（STEP-1〜STEP-218 全章 + 索引）。全参照を機械マーカー「Governance Policy」で完全収集し、原文を file:line で保持した。

## 1. 参照の完全収集（4件）

- ADOPTION_ALIGNMENT — 100-124.md:11930
  > これは候補リストであり、最終的な禁止条件は正式採用された Security / Governance Policy と整合させなければならない。
- ADOPTION_DEFERRAL — 100-124.md:11197
  > 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う。
- ADOPTION_DEFERRAL — 100-124.md:11602
  > Policy Author が Policy を承認できるか、Exception Requester が自身の例外を承認できるかは、別途採用された Governance Policy に従う。必要な責務分離が確認できない場合、承認済みと扱わない。
- APPLICATION_REFERENCE — 175-199.md:21224
  > Finding の存在だけでは、違反の重大性や裁定上の影響は確定しない。重大度・影響範囲・ブロッカー該当性は、適用される Validation Profile と Governance Policy によって決定する。

## 2. 同族の unnamed ポリシー遅延（Governance Policy の名前なし）

- 100-124.md:6925 — リスク例外を受容した Finding は、原則として「修正済み」として Closure しない。例外を保持した状態と残留リスクを明示し、別途採用されたポリシーで例外付き Closure を認める場合のみ、その区別を維持した状態を使用する。
- 200-218.md:9103 — この分類例自体は保持期間を定義しない。各 Class の具体的な期間・保留条件・破棄権限は、正式採用された Policy によって別途定義されなければならない。
- 200-218.md:9990 — これらの具体値・運用権限は、別途採用された規範契約で定義されなければならない。

## 3. 内容の存在判定

判定規則 R2: 遅延された質問（認定の必要条件 / 各遷移を承認する主体 / Policy Author・Exception Requester の承認権限 / 最終的な禁止条件）に答える、遅延自身ではない規範条項の数を機械カウントする。

| 質問マーカー | 遅延以外による回答条項数 |
|---|---|
| 認定の必要条件 | 0 |
| 各遷移を承認する主体 | 0 |
| Policy Author / Exception Requester の承認権限 | 0 |
| 最終的な禁止条件 | 0 |

回答条項合計: 0 → 採用された Governance Policy の内容は既存仕様中に**存在しない**。

ただし Policy インフラ契約は存在する（Policy Registry・Policy Binding・Policy Evaluation Engine・PDP/PEP・Coverage Policy Registry・Audit Policy Versioning・Policy rollout/activation 等、63 件の Policy 見出し）。これらは Policy レコードの構造・選択・評価 machinery を定義するが、採択された Policy の内容（誰が認定を承認し、どのような必要条件を満たすか）は定義しない。STEP-196 の Policy Registry entry は adoption_record_ref / approval_ref を REQUIRED として要求する側であり、その参照先自体が存在しない。

関連する局所規範（原文保持）:
- 100-124.md:11602 の帰結規則「必要な責務分離が確認できない場合、承認済みと扱わない」は存在するが、承認権限そのものは遅延。
- 125-149.md:6696 「`OSC-T-11` | 遷移承認が存在しない | 外部操作を開始しない」は不在時の動作であり、承認主体の定義ではない。

## 4. 裁定

**Governance Policy は未作成の外部文書である。** Constitution v1.0 の最小条件（DM14A REQUIRED 条項 G1・G5・G6・G7）の中で名前を持つ外部文書は Governance Policy のみ（G1 条項「認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う」）。したがって Constitution v1.0 に対して、Governance Policy は**唯一の未作成外部文書**として裁定する。

## 5. 矛盾・隣接参照の原文保持（最小条件外）

コーパスには別の名前付き外部参照も存在する。これらは Constitution v1.0 最小条件条項に現れないため裁定結果を修正しないが、原文のまま保持する。

### Security Policy（4件）

- 100-124.md:12532 — 8. 署名が要求される場合、署名対象、鍵の信頼根拠、鍵の有効期間、失効確認、署名検証失敗時の動作は、権威ある Security Policy に従わなければならない。  
- 125-149.md:15911 — | `LRC-OPEN-04` | Orphaned Authorization の自動隔離を許可する条件 | Security Policy Authority |
- 125-149.md:16708 — * 再開認可主体と実行主体の分離は、適用 Security Policy に従う。  
- 125-149.md:17803 — 主体の分離方法と例外条件は、適用 Security Policy で確定する。本表は既存実装での分離成立を意味しない。

### Validation Profile（5件）

- 175-199.md:20641 — Genesis の再現性は、同じ論理入力だけでなく、同じ入力バイト列、Builder、Schema、Validation Profile、依存ライブラリ、シリアライズ規則など、結果に影響する条件が固定されている場合に評価する。
- 175-199.md:20666 — | Validation Profile | 検証規則とプロファイル |
- 175-199.md:21224 — Finding の存在だけでは、違反の重大性や裁定上の影響は確定しない。重大度・影響範囲・ブロッカー該当性は、適用される Validation Profile と Governance Policy によって決定する。
- 175-199.md:21818 — | ST-199-11 | Validation Profile が変更される | 適用規則に基づく再評価要否を記録 |
- 200-218.md:7477 — * 適用される Contract・Policy・Validation Profile の版。  

## 6. metrics

- corpus_files: 10
- governance_policy_references: 4（採用遅延2・採用整合1・適用1）
- generic_policy_deferrals: 3
- policy_infrastructure_headings: 63
- content_answer_clauses: 0
- content_present: false
- doc_status: UNCREATED_EXTERNAL_DOCUMENT
- sole_for_constitution_v1: true
