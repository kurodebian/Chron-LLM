# DM13 — 憲法ギャククロージャ裁定（憲法的ギャップクロージング裁定）

DM12 が「参照されているが規範的に定義されていない」と識別した 8 ギャップを、検証済みアーティファクトのみで裁定した。
修復なし・意味発明なし・ロードマップなし。判定規則: NORMATIVELY_DEFINED = 保持者+定義 / PARTIALLY_DEFINED = 保持者または定義、または制約のみ（延期記述を含む) / UNDEFINED = いずれもなし。

| gap | 内容 | 判定 | 制約数 | 保持者 | 定義 | kernel component |
|---|---|---|---|---|---|---|
| G1 | Transition-approval Governance Policy | PARTIALLY_DEFINED | 0 | no | no | adjudication_anchor |
| G2 | Scheduler authority holder (named entity) | PARTIALLY_DEFINED | 2 | no | no | commit_authority_boundary |
| G3 | Named Reviewer holder | NORMATIVELY_DEFINED | 0 | yes: 裁定者, 承認主体, 承認者, 監査者, ADJUDICATOR, 裁定主体 | yes | adjudication_anchor |
| G4 | Undefined authority concepts (A6) | UNDEFINED | — | no | no | — |
| G5 | Normative ratification (draft status) | UNDEFINED | — | no | no | — |
| G6 | STEP-5 chapter | UNDEFINED | — | no | no | — |
| G7 | Operational lifecycle semantics for UNKNOWN/IN_DOUBT | PARTIALLY_DEFINED | 1 | no | yes | uncertainty_preservation |
| G8 | Trust-root / key-rotation authority holders | PARTIALLY_DEFINED | 2 | no | no | evidence_registry |

判定集計: NORMATIVELY_DEFINED 1 / PARTIALLY_DEFINED 4 / UNDEFINED 3 (total 8)

## ギャップ別証拠（原文）

### G1 — Transition-approval Governance Policy → PARTIALLY_DEFINED
- 延期記述 [DM3 DM3-00026] 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う
- 延期記述 [DM4C DM4C-00370] 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う
- クロージ帰属（原文）: DM4C-00370: 別途採用された Governance Policy に従う
- kernel component: adjudication_anchor

### G2 — Scheduler authority holder (named entity) → PARTIALLY_DEFINED
- detail: Named Scheduler concept unresolved in DM9 (0 scheduler/schedule tokens); A5 tier holder = AUT-035 commit-ordering authority
- 制約 [DM3 DM3-00060] * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない
- 制約 [DM5 DM4C-00020] * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない
- クロージ帰属（原文）: DM3-00060 prohibition: Commit 順序を決める権限を…委譲してはならない
- kernel component: commit_authority_boundary

### G3 — Named Reviewer holder → NORMATIVELY_DEFINED
- detail: 矛盾保持: DM12 の not-defined 一覧は 'Reviewer' 実体名（DM4 未解決）を挙げるが、機械判定は DM9 A3 保持者（裁定者/裁定主体/ADJUDICATOR…）+ 肯定的裁定記述を検出。NFA-T-02「裁定者の権限不明」記述は原文のまま保持（caveat_samples）。
- 不明/未確定記述（矛盾原文保持） [DM3 DM3-00012] | NFA-T-02 | 裁定者の権限不明 | 裁定を確定しない |
- 不明/未確定記述（矛盾原文保持） [DM4C DM4C-00225] | NFA-T-02 | 裁定者の権限不明 | 裁定を確定しない |
- 定義 [DM3 DM3-00009] | NCI-OPEN-12 | 規範的競合の裁定主体と優先順位 |
- 定義 [DM3 DM3-00013] | NFA-INV-02 | 裁定主体の権限を検証できなければ確定裁定としない
- kernel component: adjudication_anchor

### G4 — Undefined authority concepts (A6) → UNDEFINED
- detail: DM9 metrics: 22 entities classified A6 Undefined
- A6 entities: AUTHORITY, AUTHORITY_GAP, AUTHORITY_RULE_UNRESOLVED, AUTHORIZATION, CCC-GATE-E, DEFERRED_WITH_AUTHORITY, DR-09_AUTHORITY_DRIFT, GATED, Issuer, OUT_OF_AUTHORITY, Orphaned Authorization, Writer, authority_matrix.md, authority_ref, システム, 主体, 報告主体, 権限主体, 発行主体, 管理者, 評価主体, 認可主体

### G5 — Normative ratification (draft status) → UNDEFINED
- detail: DM2 records on disk carry VERSION 0.1.0-draft: 191 occurrences (no ratification statement in evidence)

### G6 — STEP-5 chapter → UNDEFINED
- detail: chapters_index.md carries no STEP-5 content line; gap cited in system_type_adjudication.md §1
- chapters_index.md: | **STEP-5** | yes | `1-74.md` L287 | 3 |
- chapters_index.md: | 8 | `STEP-5.8` | Step 5.8 — Schema 許容値ギャップ一覧 | `1-74.md` | 863 |
- chapters_index.md: | 53 | `STEP-50` | Step 50 — Contract Corpus Inventory / Baseline Manifest / Evidence-Bound Coverage Audit C… | `1-74.md` | 14831 |
- chapters_index.md: | 54 | `STEP-51` | Step 51 — Semantic Corpus Classification / Normative Role Assignment / Evidence-Bound Cla… | `1-74.md` | 15499 |

### G7 — Operational lifecycle semantics for UNKNOWN/IN_DOUBT → PARTIALLY_DEFINED
- 制約 [DM3 DM3-00041] `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない
- 定義 [DM3 DM3-00049] 裁定規則が存在しない場合、矛盾を `RECONCILIATION_CONFLICTED` として保持し、権限ある主体へエスカレーションする
- 定義 [DM3 DM3-00248] 次のいずれかに該当する場合、ポリシーに従って人間または権限を持つ裁定主体へエスカレーションする
- kernel component: uncertainty_preservation

### G8 — Trust-root / key-rotation authority holders → PARTIALLY_DEFINED
- 不明/未確定記述（矛盾原文保持） [DM3 DM3-00356] 必要な検証プロファイルが不明、署名鍵の信頼状態が不明、発行主体の権限根拠が欠落、あるいは取消し状態を確認できない場合、該当次元を成功と推定しない
- 不明/未確定記述（矛盾原文保持） [DM3 DM3-00379] 暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない
- 不明/未確定記述（矛盾原文保持） [DM4C DM4C-00329] 必要な検証プロファイルが不明、署名鍵の信頼状態が不明、発行主体の権限根拠が欠落、あるいは取消し状態を確認できない場合、該当次元を成功と推定しない
- 制約 [DM3 DM3-00379] 暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない
- 制約 [DM5 DM4C-00332] 暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない
- 延期記述 [DM3 DM3-00395] Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する
- 延期記述 [DM4C DM4C-00128] Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する
- kernel component: evidence_registry

## カーネルをブロックするギャップ

- G1 (PARTIALLY_DEFINED) → adjudication_anchor
- G2 (PARTIALLY_DEFINED) → commit_authority_boundary
- G7 (PARTIALLY_DEFINED) → uncertainty_preservation
- G8 (PARTIALLY_DEFINED) → evidence_registry

影響される原則（closure_prerequisites.json）: G2→P1,P2 / G1→P8 / G3→P8 / G7→P3 / G8→P9

## クロージ帰属（コーパスの延期記述のみ）

- G1: DM4C-00370: 別途採用された Governance Policy に従う
- G2: DM3-00060 prohibition: Commit 順序を決める権限を…委譲してはならない

帰属が証拠に存在しないギャップは「不存在」として記録した（発明しない）。

## 推奨次フェーズ（推奨であり証拠ではない）

DM14_AUTHORITY_RESOLUTION_EXTENSION — resolve the 22 A6 authority concepts using DM4 resolution evidence paths (PATH-A extension per project_direction_report.md); flagged as recommendation, not evidence

