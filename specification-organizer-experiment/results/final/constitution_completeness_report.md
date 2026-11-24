# DM14A — Constitution Completeness Criteria

Inputs: DM12 (governance_kernel_outline.json) + DM13 (constitutional_gap_closure.json) + DM9 report + adjudication docs + DM2 records on disk.
Evidence only: each classification cites a verbatim clause. No architectural opinions, no future design.

## Classification rule (declared, mechanical)

REQUIRED ← closure-obligation clause (定義しなければならない / に従う / 採用) present;
DEFERRED ← explicit deferral clause (別途) present, no closure obligation;
INTENTIONALLY_UNDEFINED ← deliberate not-resolved clause present;
OPTIONAL ← no closure-obligation clause names the item.
Special handling: G4 ← DM9 method statement; G5 ← corpus VERSION draft field + measured ratification absence; G6 ← corpus's own gap audit record.

## Gap classifications

| gap | classification | evidence |
|---|---|---|
| G1 Transition-approval Governance Policy | REQUIRED | closure-obligation clause present: 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う |
| G2 Scheduler authority holder (named entity) | OPTIONAL | no closure-obligation clause names this item; functional holder defined elsewhere |
| G3 Named Reviewer holder | OPTIONAL | holders + positive statements exist (DM13 G3 detail, contradiction preserved); no closure-obligation clause in corpus |
| G4 Undefined authority concepts (A6) | INTENTIONALLY_UNDEFINED | DM9 method statement (authority_report.md): | Authority | ENT-021 AUTHORITY, ENT-022 AUTHORITY_GAP, ENT-023 AUTHORITY_RULE_UNRESOLVED, ENT-025 AUTHORIZATION, ENT-049, ENT-056, ENT-149, ENT-150, ENT-221 | A6 (authority tokens; semantics undefined in evidence) |; 22 entities A6 |
| G5 Normative ratification (draft status) | REQUIRED | corpus declares VERSION 0.1.0-draft (191 occurrences in DM2 records on disk); ratification clause measured: 0 hits in DM3/DM4C/DM5/DM10/DM11 text |
| G6 STEP-5 chapter | REQUIRED | corpus's own audit record: - 章数 226、STEP-1〜STEP-218（枝番 1a/1b, 2a/2b, 3a/3b, 154a/b, 155a/b, 161a/b, 162a/b, 218a/b、欠番 STEP-5）— `chapters_index.md` 監査記録。 |
| G7 Operational lifecycle semantics for UNKNOWN/IN_DOUBT | REQUIRED | closure-obligation clause present:  `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない 裁定規則が存在しない場合、矛盾を `RECONCILIATION_CONFLICTED` として保持 |
| G8 Trust-root / key-rotation authority holders | DEFERRED | deferral clause [DM3 DM3-00395] Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する |

Supporting verbatim clauses:

- G1 obligation+deferral: 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う
- G7 closure obligation: `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない
- G2 (OPTIONAL): functional holder AUT-035 defined; guard clause * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない
- G8 (DEFERRED): preservation clause 暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない

## Categories

1. REQUIRED: G1, G5, G6, G7
2. OPTIONAL: G2, G3
3. INTENTIONALLY_UNDEFINED: G4
4. DEFERRED: G8

## Constitutional completeness score (declared rubric)

- gap criterion: 4/8 gaps need no closure or are closed (w 0.5)
- kernel criterion: 6/8 components unblocked by open REQUIRED gaps (w 0.5); blocked: adjudication_anchor, uncertainty_preservation
- score = 0.5×0.500 + 0.5×0.750 = **62.5%**

## Minimum conditions for Constitution v1.0 (closure obligations the corpus itself states)

| condition | gap | evidence |
|---|---|---|
| Governance Policy adopted | G1 | 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う |
| UNKNOWN resolution semantics defined (解決条件・責任主体・再照合期限・エスカレーション先) | G7 | `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない |
| draft status ratified (non-draft normative version) | G5 | VERSION 0.1.0-draft x191; ratification hits measured: 0 |
| STEP-5 numbering gap closed | G6 | - 章数 226、STEP-1〜STEP-218（枝番 1a/1b, 2a/2b, 3a/3b, 154a/b, 155a/b, 161a/b, 162a/b, 218a/b、欠番 STEP-5）— `chapters_index.md` 監査記録。 |

G2 (scheduler named entity), G3 (Reviewer English name), G4 (A6 concepts), G8 (trust/key rotation)
are NOT minimum conditions: the corpus names no closure obligation for them (G4 stays unresolved by DM9's
no-guessing method; G8 is deferred by verbatim clause). Closure mechanism for G1 is stated by the corpus
as a separately adopted Governance Policy; no design is proposed here.

