# Constitution Acceptance Record — Chron-LLM (DM20)

Recording phase only: all content below is transcribed or parsed from DM12..DM19 artifacts.
Verbatim citations re-audited against md_sheets at generation time.

## Constitutional principles (DM12, 9)
- P1: Canonical History is the sole canonical truth; only the Kernel Commit Authority finalizes changes to it.
- P2: No component may modify Canonical History outside the Commit Protocol; direct mutation is prohibited.
- P3: Uncertainty is preserved, never collapsed: an unknown outcome is not abandonment and must not be rounded to success/failure.
- P4: Every permission is paired with an explicit prohibition (guard + deterrence); prohibitions are the dominant explicit predicate class.
- P5: Authority is evidence-bound: operations require authority evidence bound to identity, position, and outcome.
- P6: Revocation propagates: invalidation of a decision must revalidate dependents; revocation creates no new execution authority by itself.
- P7: Recovery and replay are deterministic reconstructions of state from canonical history, not heuristics.
- P8: LLM output is confined to candidate generation and critique; adjudication authority rests on deterministic validators and adjudicators.
- P9: Replication is evidence, not authority: replica counts or digest agreement never establish canonical commit authority.

Final constitutional statement (DM12, verbatim):
> The irreducible core of Chron-LLM Canonical History Governance is the Kernel Commit Authority — the sole authority subject that finalizes changes to Canonical History — exercised only through evidence-bound, revocable authorization guarded by explicit prohibitions, deterministic validation gates, and preserved uncertainty (UNKNOWN/IN_DOUBT), such that Canonical History remains the only canonical truth.

## Constitutional layers (DM12, 18)
- Canonical History — 19 artifact hits
- Commit Authority — 8 artifact hits
- Authority — 506 artifact hits
- Validation — 136 artifact hits
- Evidence — 108 artifact hits
- Acceptance — 37 artifact hits
- Certification — 51 artifact hits
- Governance — 30 artifact hits
- Adjudication — 101 artifact hits
- Prohibition/Guard — 220 artifact hits
- Uncertainty Preservation — 2 artifact hits
- Dependency Registry — 25 artifact hits
- Replay / Determinism — 19 artifact hits
- Recovery / Safe-State — 46 artifact hits
- Audit / Observability — 49 artifact hits
- Registry Integrity — 14 artifact hits
- Quarantine — 9 artifact hits
- Distributed Consistency — 14 artifact hits

## Governance kernel (DM12, 8 boundaries)
- commit_authority_boundary
- canonical_history_ledger
- validation_gate_plane
- prohibition_guard_set
- uncertainty_preservation
- authorization_revocation_propagation
- evidence_registry
- adjudication_anchor
Kernel note (verbatim): Components are constitutional boundaries, not pipelines: DM11 measured 0 directed transition edges, so no ordering/workflow is asserted.

## Root authority
- md_sheets/1-74.md:25600 — Kernel                \= 正規履歴への Commit の唯一の権限主体
- Non-delegable: md_sheets/1-74.md:8605 — * Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない。
- Kernel finalizes only via Commit Protocol: md_sheets/100-124.md:114
- Kernel is the only DEFINED authority subject (DM18 matrix: DEFINED=1, PARTIALLY_DEFINED=11, UNDEFINED=4).

## External authority boundary (DM19 adjudication)
- Primary classification: C_EXTERNAL_RESPONSIBILITY
- Corpus presupposes adopted norms as external inputs: 別途採用された x4, 採用済み x143
- Authority is verified (Authority Validator), never granted by the system.
- Internal authority-of-authorities deliberately forbidden:
  - anti-Bootstrap: md_sheets/175-199.md:19837
  - anti-self-adoption: md_sheets/100-124.md:12239
- Adoption authority holder: UNDEFINED (DM18).

## Completion status
- Constitution v1.0: NOT RATIFIED (DM18 — ratification subject absent, ratification tokens 0 corpus hits)
- Governance Policy v1.0: STATUS = DRAFT (PROPOSED) — closure takes effect only on adoption event (DM17) — adoption CONDITIONAL (DM18 PART 3)
- Constitution completeness: 62.5% justified (DM14A rubric, reaffirmed by DM18 evidence-only rule);
  68.75% is a conditional projection contingent on an adoption event that cannot occur today (DM17).
- Gap ledger (DM14A, parsed verbatim):
  | G1 Transition-approval Governance Policy | REQUIRED | closure-obligation clause present: 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う |
  | G2 Scheduler authority holder (named entity) | OPTIONAL | no closure-obligation clause names this item; functional holder defined elsewhere |
  | G3 Named Reviewer holder | OPTIONAL | holders + positive statements exist (DM13 G3 detail, contradiction preserved); no closure-obligation clause in corpus |
  | G4 Undefined authority concepts (A6) | INTENTIONALLY_UNDEFINED | DM9 method statement (authority_report.md): | Authority | ENT-021 AUTHORITY, ENT-022 AUTHORITY_GAP, ENT-023 AUTHORITY_RULE_UNRESOLVED, ENT-025 AUTHORIZATION, ENT-049, ENT-056, ENT-149, ENT-150, ENT-221 | A6 (authority tokens; semantics undefined in evidence) |; 22 entities A6 |
  | G5 Normative ratification (draft status) | REQUIRED | corpus declares VERSION 0.1.0-draft (191 occurrences in DM2 records on disk); ratification clause measured: 0 hits in DM3/DM4C/DM5/DM10/DM11 text |
  | G6 STEP-5 chapter | REQUIRED | corpus's own audit record: - 章数 226、STEP-1〜STEP-218（枝番 1a/1b, 2a/2b, 3a/3b, 154a/b, 155a/b, 161a/b, 162a/b, 218a/b、欠番 STEP-5）— `chapters_index.md` 監査記録。 |
  | G7 Operational lifecycle semantics for UNKNOWN/IN_DOUBT | REQUIRED | closure-obligation clause present:  `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない 裁定規則が存在しない場合、矛盾を `RECONCILIATION_CONFLICTED` として保持 |
  | G8 Trust-root / key-rotation authority holders | DEFERRED | deferral clause [DM3 DM3-00395] Signature検証に成功した場合も、署名主体の権限、署名時のPolicy、鍵の有効性、署名対象Claimの真偽を別途検証する |

## Open obligations (corpus-evidenced)
- O1 G7: md_sheets/100-124.md:19818 — `OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない。
- O2 G1: md_sheets/100-124.md:11197 — 認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う。
- O3 adoption authority holder required: md_sheets/175-199.md:19952
- O4 adoption authority open question: md_sheets/175-199.md:20513
- O5 adoption approval conditions OPEN: md_sheets/1-74.md:30586
- O6 formalization pending Kernel-contract alignment: md_sheets/1-74.md:29714
- O7 G6 STEP-5 numbering gap (chapters_index audit record, DM14A ledger above)
- O8 G5 VERSION fields draft-only until ratification (DM14A ledger above)

## Explicitly external responsibilities (verbatim deferral clauses)
- Transition approval + recognition conditions: md_sheets/100-124.md:11197
- Policy Author / Exception Requester approval powers: md_sheets/100-124.md:11602
- Concrete runtime values / operational authority: md_sheets/200-218.md:9990
- Emergency authority scope only via separately adopted contract: md_sheets/200-218.md:15059
- Constitution adoption/ratification authority itself (DM19: external precondition, holder nowhere named)
- Signature/trust root: deferred by verbatim clause (DM14A G8 DEFERRED — not a blocker)

## Final statement
PROVEN (artifact-backed): the constitutional architecture — 9 principles, 18 layers, 8 kernel boundaries,
Kernel as sole defined root authority (non-delegable); the complete authority chain up to the adoption
authority; the DM17 draft closes G1 normatively on adoption; the authority-of-authorities absence is a
deliberate external boundary (DM19 primary C), not an oversight.
NOT PROVEN: any ratification or adoption event today (no authority holder exists; Q4 of DM18: validity
cannot emerge from currently defined authorities alone); G7 resolution semantics; G6 numbering;
Governance Policy or Constitution v1.0 in force status; identity of any authority holder.
OUTSIDE CONSTITUTIONAL SCOPE: the external adoption act and the origin of its authority; concrete
runtime values and operational limits (200-218.md:9990); signature/trust root (deferred to Trust Policy);
authority assignment and holder selection — the corpus verifies authority, never grants it.

Record verdict: The constitutional authority model of Chron-LLM is a closed fact-finalization system (Kernel-only Canonical Commit) that deliberately forbids self-bootstrapping and presupposes norm adoption as an external act performed by a pre-existing authority it verifies but never grants — so the authority that would adopt the constitution itself exists outside the corpus and is nowhere named.