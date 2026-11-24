# Governance Policy v1.0 — Closure Draft (C1 / C2 / C3 only)

VERSION = 1.0-proposed (document version identifier; distinct from schema versions per existing separation policy)
STATUS = DRAFT / PROPOSED (pre-adoption; rules containing MUST are PROPOSED per existing rule 1-74.md:30083)
Scope: only the three closure items C1, C2, C3. No other obligation, authority, state class, layer, trust, scheduling, or execution concept is added.

## C1 — Governance Authority Registry

Purpose: Define how approval authority is defined, stored, and revoked — the closure scope stated verbatim in STEP-45 45.14 item 1 — and supply the approving subject required by 100-124.md:11197.

Normative text:
1. 承認権限は、Governance Authority Registry の記録によってのみ定義・保存・失効する。 MUST
2. Registry の各記録は、権限主体と適用範囲を保持し、記録を発行・承認した主体が明示され、 対象決定から独立して検証可能でなければならない。 MUST
3. Kernel の各状態遷移を承認する主体は、採用された Registry の記録に従う。 認定の必要条件として、承認主体の権限と適用範囲を決定的検証で検証し、証拠参照を記録する（既存の検証要件が適用される）。 MUST
4. 該当する記録が存在しない場合、または必要な検証ができない場合、当該遷移を承認済みと 扱わない。 MUST NOT
5. 失効は、理由と権限、および失効の適用範囲を記録して行い、履歴から元記録を削除してはならない（既存の保存規則が適用される）。 MUST
6. Registry の記録は、対象決定の提案・実行・検証の主体によって作成・変更してはならない。 役割ごとに個別の記録が存在し独立検証された場合のみ許容する（C2 が適用される）。 MUST NOT

Evidence basis (verbatim, re-audited from disk):
- md_sheets/1-74.md:12388 — 1. Governance Authority Registry — 承認権限の定義・保存・失効方式。
- md_sheets/1-74.md:12408 — GOVERNANCE\_AUTHORITY            \= UNRESOLVED
- md_sheets/100-124.md:11197 — 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う。
- md_sheets/1-74.md:12430 — Step 45 では、提案・承認・実行・検証・Risk Acceptance・Freeze・Production Authorization を別々の決定として定義した。ただし、権限レジストリ、Risk Acceptance Policy、証拠受入規則、Freeze の正式条件は未確定である。Governance の完全性や外部規範への適合性は証明されていない。
- md_sheets/1-74.md:12032 — 6. 承認主体の権限と適用範囲が検証されている。
- md_sheets/1-74.md:11478 — | `REVOKE_CAPABILITY` | 不正利用の可能性がある権限の失効 | 失効の適用範囲を記録 |
- md_sheets/125-149.md:12665 — * 失効裁定権限
- md_sheets/100-124.md:21400 — Trust Policy の発行・改訂・承認主体は明示されなければならない。
- md_sheets/1-74.md:20121 — * `REVOKED` / `INVALIDATED` は理由と権限を記録する。履歴から元 Evidence を削除してはならない。
- md_sheets/100-124.md:11586 — | Exception Authority | 指定された範囲の例外を承認できる権限主体 |

Referenced constitutional principles: P4, P5, P8
Referenced kernel components: adjudication_anchor, evidence_registry, validation_gate_plane
DM16 blocking items closed: Governance Authority Registry

Expected closure effect: Resolves GOVERNANCE_AUTHORITY = UNRESOLVED (STEP-45 45.15); closes DM16 blocking item 'Governance Authority Registry'; satisfies the approver-subject obligation of 100-124.md:11197.

## C2 — Role Separation Contract

Purpose: Define the admissible bounds of same-subject participation across proposal, approval, execution, verification, exception, and emergency roles — the unresolved marker at 1-74.md:11981 and 45.14 item 2.

Normative text:
1. 提案・承認・実行・検証・Risk Acceptance・Freeze・Production Authorization は別々の決定である（既存の定義が適用される）。
2. 承認は、承認主体の権限と適用範囲が検証された Registry の記録に基づなければならない。 提案のみを、検証された権限の代替にしてはならない。 MUST
3. 職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。複数役割への関与は、役割ごとの個別の記録が存在し独立検証された場合のみ許容する（既存の分離規則が適用される）。 MUST NOT
4. 必要な職務分離が確認できない場合、当該決定を承認済みと扱わない（既存の規則が適用される）。 MUST NOT
5. 例外は、指定された範囲の例外を承認できる Exception Authority の承認を必要とする。 Exception Requester の自己例外、Policy Author の自己承認は、採用された Governance Policy と 個別に検証された Registry の記録がある場合のみ許容する（既存の規則が適用される）。 MUST
6. 緊急変更は、Emergency Authority の記録、承認、事後検証、期限を必要とする。Registry の記録に 根拠を持たない権限は、通常の Commit 規則を代替してはならない（既存の禁止が適用される）。 MUST NOT

Evidence basis (verbatim, re-audited from disk):
- md_sheets/1-74.md:12430 — Step 45 では、提案・承認・実行・検証・Risk Acceptance・Freeze・Production Authorization を別々の決定として定義した。ただし、権限レジストリ、Risk Acceptance Policy、証拠受入規則、Freeze の正式条件は未確定である。Governance の完全性や外部規範への適合性は証明されていない。
- md_sheets/100-124.md:2875 — 職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。具体的な分離要件が未確定の場合は、既存の権限・セキュリティ契約との整合を確認する。
- md_sheets/1-74.md:11981 — 職務分離の例外、緊急時の兼務、代替承認者の条件は未確定とする。
- md_sheets/1-74.md:12400 — 13. Emergency Change — 緊急変更の承認・事後検証・期限。
- md_sheets/1-74.md:10619 — 13. Emergency Authority — 緊急操作の権限と制約。通常の Commit 規則との関係。
- md_sheets/100-124.md:11602 — Policy Author が Policy を承認できるか、Exception Requester が自身の例外を承認できるかは、別途採用された Governance Policy に従う。必要な責務分離が確認できない場合、承認済みと扱わない。
- md_sheets/100-124.md:12154 — 11. CPG-INV-11 — Exception Authority: 例外は指定された権限主体の承認を必要とする。
- md_sheets/150-174.md:18818 — `confidence` は、定義済みの方法で生成される補助情報に限る。確信度が高いことを、証拠が存在することや裁定権限の代替にしてはならない。

Referenced constitutional principles: P4, P8
Referenced kernel components: prohibition_guard_set, adjudication_anchor
DM16 blocking items closed: Role Separation, Emergency Change

Expected closure effect: Resolves 1-74.md:11981 (職務分離の例外・緊急時の兼務・代替承認者の条件未確定) and 45.14 item 2; closes DM16 items 'Role Separation' and 'Emergency Change'; supplies the separation precondition referenced by 100-124.md:11602.

## C3 — Adoption/Ratification Authority Clause

Purpose: Define how this Governance Policy is formally adopted by an authority-holding subject, satisfying the corpus Contract Adoption requirement 175-199.md:19952.

Normative text:
1. 本 Governance Policy の正式採用は、権限を持つ主体によって行われ、AdoptionAuthorizationRecord と AdoptionCommitRecord として記録する（既存の採用執行概念が適用される）。 MUST
2. 本 Policy の発行・改訂・承認主体は明示されなければならない（既存の明示主体規則が適用される）。 MUST
3. 正式採用が記録されるまで、本契約の STATUS は DRAFT / PROPOSED であり、採用済み規範として 適用してはならない（既存の採用前規則が適用される）。 MUST NOT
4. 採用・承認・裁定の権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない（既存の禁止が適用される）。 MUST NOT
5. 採用時、VERSION は文書バージョン識別子として 1.0 となる（Schema バージョンとの分離は既存の方針が適用される）。 MUST

Evidence basis (verbatim, re-audited from disk):
- md_sheets/175-199.md:19952 — 2. Contract Adoption — 特定の契約・バージョンが、権限を持つ主体によって正式採用されたか。
- md_sheets/100-124.md:15 — \- AdoptionAuthorizationRecord
- md_sheets/100-124.md:17 — \- AdoptionCommitRecord
- md_sheets/1-74.md:3 — はい。「モデル選定・分類候補生成（A1A-SCA 専用）」を Design Note v0.2 の追加項目として採用する方向で進めてよいと判断します。ただし、設計上の原則への合意と、モデル自体の正式採用は分離します。
- md_sheets/1-74.md:30083 — 本ドラフトでは、`MUST`、`MUST NOT`、`SHOULD`、`MAY` を規範候補として使用する。正式採用前は、これらの語を含む規則も `PROPOSED` であり、既存システムに対する有効な規範として扱わない。
- md_sheets/1-74.md:8605 — * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない。
- md_sheets/1-74.md:11861 — STATUS                  \= DRAFT
- md_sheets/1-74.md:192 — | SCA-S01 | `audit_version` | `VERIFIED` | Schema は `"A1A-SCA.0.1"` に固定。Contract の `0.1.0-draft` は文書バージョンなので、別の識別子として扱う方針と整合 |
- md_sheets/1-74.md:30586 — | LSR-OPEN-20 | 本契約を既存の Chron-LLM 契約体系に正式採用するための依存・承認・回帰検証条件。 |

Referenced constitutional principles: P1, P2, P8, P9
Referenced kernel components: commit_authority_boundary, adjudication_anchor
DM16 blocking items closed: Compliance Mapping

Expected closure effect: Satisfies Contract Adoption requirement 175-199.md:19952 for this contract; enables the ratification signature and closes the DM16 ratification blocker (Compliance Mapping / ratification hits = 0) for this policy. External-norm conformance remains NOT_VERIFIED — out of scope.
