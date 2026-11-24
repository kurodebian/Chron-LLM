# システム種別裁定 — STEP-1〜218 仕様群（md_sheets 226章）

日付: 2026-11-24。裁定方式: 存在している要求・制約・不変条件・権限モデル・用語体系のみから種別を特定する（不足列挙は行わない）。

## 1. 仕様群の形状（証拠）

- 章数 226、STEP-1〜STEP-218（枝番 1a/1b, 2a/2b, 3a/3b, 154a/b, 155a/b, 161a/b, 162a/b, 218a/b、欠番 STEP-5）— `chapters_index.md` 監査記録。
- 各章は CONTRACT_ID を持つ規範契約文書（例 STEP-125: `CHRON-EVIDENCE-ACCEPTANCE-LIFECYCLE-125`、`VERSION: 0.1.0-draft`、"文書メタデータ・規範状態"節）。
- 全 226 章が STEP 番号を持つ契約章（H1 226 / step reference 226 / canonical 226）。

## 2. 用語体系の分布（ corpus 全文 5,085,041 文字からの実測出現数）

| 語 | 出現 | 含意 |
|---|---|---|
| UNKNOWN | 2053 | 不確実性の明示的温存（二値化禁止） |
| Evidence | 1822 | 証拠紐付け |
| Policy | 1731 | 政策レジストリ/解決 |
| Canonical History | 1706 | 正準履歴＝唯一の真実 |
| Contract | 1539 | 規範契約 |
| Recovery | 1538 | 決定論的復旧 |
| FAIL+PASS | 2355 | ゲート判定 |
| Certificate | 1055 | 証明書の生命周期 |
| Authority / Authorization | 2047 | 権限体系（支配的語彙） |
| Replay / Digest | 1550 | 決定論再生・同一性 |
| Canonical Commit / Commit Authority | 648 | 単一コミット権限 |
| Gate | 462 | 受入ゲート |
| WAL | 451 | 永続履歴台帳 |
| Revocation | 422 | 失効・伝播 |
| Trust | 392 | 証拠信頼 |
| Lease + Permit | 464 | 実行バウンド権限 |
| Fencing / Split-Brain / Quorum | 266 | 分散保護 |
| Deterministic | 131 | 決定論性 |
| LLM | 729 | LLMは支配対象として登場 |

## 3. DMチェーンが測った権限モデルの偏り（実測）

- DM3: 402 fact のうち AuthorizationFact 294（73%）、ProhibitionFact 66、RequirementFact 16、DependencyFact 24。
- DM4C: 376 invariant のうち I3 Authority 287（76%）。
- DM5: 80 IR node のうち prohibition 66（83%）。DM6: must_not のみ EXPLICIT（66 node）。
- DM9: 権限主体 35、境界 110、認可契約バインド 292/302。
- DM10: 検証済み state 16 の中心は認可結果・ゲート結果・検証結果（REVIEW_STATUS/VALIDATION_STATUS/EXECUTION_GATE 軸）。

## 4. 章タイトルから読む構造（段階クラスタ）

- STEP-16〜22: 形式状態機械（5直交軸 REVIEW_STATUS / VALIDATION_STATUS / CANDIDATE_STATUS / EVIDENCE_STATUS / EXECUTION_GATE）、遷移 TR-01〜12 の「ガード＋抑止（禁止事項）ペア」、不変条件の形式化。
- STEP-23〜32: Commit 原子性、WAL、`Recover(H)=S` の決定論復旧、IN_DOUBT 温存・不在証明、Commit Authority / Authorization Policy（STEP-28）、Kernel Commit Linearization（STEP-30）。
- STEP-33〜45: 監査証跡・遠隔監視・Safe Degradation・信頼境界・Capability Authorization・脅威モデル。
- STEP-46〜50: 正規契約レジストリ、Normative Source of Truth、契約優先順位・競合裁定。
- STEP-51〜60: 意味抽出（Claim-Evidence 分離・Unknown-Preservation）、証拠信頼・受入決定、append-only/tamper-evident レジストリ。
- STEP-61〜99: 決定生命周期統治、失効伝播・下流無効化、分散 quorum/fencing/split-brain 防止、復旧再進入ゲート、Safe-State 復帰。
- STEP-100〜105: 規範採用実行、Canonical Baseline 確立、freeze。
- STEP-106〜124: 決定論監査実行、網羅性証明、authorization lease、実行バウンド再検証、重複実行防止。
- STEP-125〜174: 失効伝播閉包、証明書 publication/consumer 収束、復旧ループ統治・Circuit Breaker、scheduler 完全性・failure injection。
- STEP-175〜199: replay・決定論 state 再構築、hash chain・checkpoint attestation・tamper evidence、Commit Admission Atomicity、WAL 復旧、フォレンジック監査チェーン、trust root・key rotation。
- STEP-200〜217: Canonical History Governance の end-to-end 保証、runtime policy enforcement、assurance 決定授権・acceptance grant protocol。
- STEP-218: 規範契約の閉包・依存・競合裁定 ＋ DM-2 adoption。

## 5. 権限配置の直接証拠（chron_os_architecture_summary.md より抜粋）

- 「永続化された `Canonical History` こそが唯一の真実」（History = Canonical Truth）
- 「LLMは『候補生成』と『批判（Critique）』のレイヤーに閉じ込め、正当性や遷移の裁定権限はすべて**決定的検証器（Deterministic Validator）**に集中」
- 「レプリカは『証拠』であって『権限』ではない … 単一の正準 Commit 権限（Commit Authority）」
- 「『成功』や『ACK』という単一の概念を解体 … 到達可能性 ≠ クォーラム充足 ≠ 権限強制」
- 「確率的推測や曖昧さを一切排除し、厳格な証拠（Evidence-bound）と不変条件（Invariants）に基づく決定論的制御を貫く」

## 6. 裁定

この仕様群が最終的に生成しようとしているシステム種別は:

**単一コミット権限を核とする決定論的ガバナンス・カーネル（Canonical History Governance Kernel / Chron-OS Kernel の権限制御平面）**

構成として確定している種別要素:
1. **Commit Authority 単一主体** — Kernel が正準コミット唯一の権限主体、Linearization・原子性・Commit Admission（STEP-28/30/192）。
2. **Canonical History 台帳** — WAL・hash chain・append-only・tamper-evident・Recover(H)=S・deterministic replay（STEP-24/25/179/193/194）。
3. **5直交軸の形式状態機械** — REVIEW/VALIDATION/CANDIDATE/EVIDENCE/EXECUTION_GATE、ガード＋抑止ペア（STEP-16〜22）。
4. **認可・証明書の生命周期平面** — Certificate registry、lease/permit、失効伝播・下流無効化・再授権（STEP-81〜90, 115〜124, 125〜149）。
5. **ゲート＋決定論検証器平面** — FAIL/PASS 判定、validator qualification、独立検証（STEP-79, 184〜186）。
6. **分散収束平面** — quorum、fencing、split-brain 防止、consumer 収束証明（STEP-75〜78, 117〜119）。
7. **復旧・安全降格平面** — Safe-State、drift 検出、recovery authorization、circuit breaker（STEP-36, 90〜95, 130〜134）。
8. **LLMは被支配レイヤー** — 候補生成と批判のみ、裁定権は検証器と Kernel に集中（抜粋5）。

つまり生成されるものは「LLM 自体」でも「知識グラフ製品」でも「汎用 OS」でもなく、**LLM の候補生成レイヤーを含む証拠駆動パイプラインの権限・統治制御平面**であり、その終端は Canonical History のガバナンス（STEP-200〜217 が全体を "Canonical History Governance" として閉包している）。語彙分布（Authority+Authorization 2047、Canonical Commit 系 648、UNKNOWN 2053、FAIL/PASS 2355）と DM 実測（AuthorizationFact 73%、I3 76%、prohibition 83%）は、この種別を「不確実性を禁止し、単一コミット権限と証跡による決定論的統治を行うカーネル」として一義的に支持する。
