# DM9 Authority Model Report

Date: 2026-11-24 | Deterministic construction from DM8 ontology + DM4C invariant
inventory + DM5 kernel IR; no LLM, no inference.

## Method
- Entity seeds: dm8 entities typed Authority(10)/Role(6)/Validator(1)/Gate(2) +
  authority_matrix.md; authority-subject tokens appearing verbatim in dm4c/dm5
  evidence; authority-concept tokens 権限主体 / Commit 順序を決める権限.
- Fields (scope / constraints / targets / boundaries / evidence) are verbatim
  statements containing the entity name, tagged by documented marker tables.
- Classification: lexical markers, priority A1>A2>A3>A4>A5, else A6 Undefined.
  Statements asserting the authority is undefined/not implemented are excluded
  from A1 matching. Gate/Artifact entities never receive role markers. Generic
  subject concepts (主体, 権限主体) never inherit holder statements.

## Focus mapping (target concept -> evidence-bound entity -> class)
| focus | bound entities | class |
|---|---|---|
| Authority | ENT-021 AUTHORITY, ENT-022 AUTHORITY_GAP, ENT-023 AUTHORITY_RULE_UNRESOLVED, ENT-025 AUTHORIZATION, ENT-049, ENT-056, ENT-149, ENT-150, ENT-221 | A6 (authority tokens; semantics undefined in evidence) |
| Approver | 承認主体, 承認者 | A3 |
| Reviewer | 監査者, 裁定者, 裁定主体, ADJUDICATOR (no entity named Reviewer) | A3 |
| Validator | ENT-229 検証者, ENT-024 AUTHORITY_VALIDATOR | A2 |
| Worker | ENT-226 ワーカー, ENT-228 実行主体, Authorized Publisher | A4 |
| Scheduler | no scheduler/schedule token in inputs (0 hits) | unresolved |
| Kernel | Kernel (AUT tier-B, verbatim in dm4c/dm5) | A1 |
| System | ENT-225 システム | A6 (role implementation explicitly not asserted: STEP-196) |
| Gate | ENT-028 CCC-GATE-E, ENT-072 GATED | A6 (authority-check points, no holder named) |

## RETURN
1. authority entity count: 35
2. authority boundary count: 110 (distinct boundary statements)
3. explicit authority contracts: 292 authorization statements bound to at least one authority entity (authorization statements total 302 = 292 dm4c AuthorizationFact + 10 dm5 authorize nodes; statements bound to any field: 374)
4. unresolved authority concepts: 24 (A6 entities + Scheduler/Reviewer focus concepts with no evidence token)
5. readiness for kernel state model: PARTIAL. Kernel is the only entity with an
   explicit A1 statement ("Kernel は、正式な Commit の唯一の権限主体である" DM4C-00026/00107/00211-00215);
   validator/review subjects carry explicit A2/A3 evidence; execution subjects carry A4.
   But most authority tokens remain A6: authority semantics (grant/revoke
   contracts) are undefined in evidence, role implementation is explicitly not
   asserted (STEP-196), and the authority_ref/authority model itself is listed
   unresolved (DM4C-00337). State vocabulary (DM7 S1-S5) still has no transitions.
6. recommended DM10 phase: DM10_STATE_MODEL_CONSTRUCTION — build the kernel state
   inventory over DM7 S1-S5 tokens using DM9 authority boundaries as constraints
   (authorization states gate on A1/A2 subjects), keeping grant/revoke contracts
   and scheduler-holder gaps as explicit unresolved items. Do NOT construct a
   dispatcher before scheduling-authority holder evidence exists (0 scheduler tokens).

## Classification distribution
| class | count |
|---|---|
| A1 Root Authority | 1 |
| A2 Validation Authority | 2 |
| A3 Review Authority | 6 |
| A4 Execution Authority | 3 |
| A5 Scheduling Authority | 1 |
| A6 Undefined | 22 |

## Metrics
| metric | value |
|---|---|
| authority_entities | 35 |
| authority_relations | 593 |
| authority_boundaries | 110 |
| undefined_authorities | 24 |
| authorization_statements_total | 302 |
| authorization_contracts_bound | 292 |
| statements_bound_any_field | 374 |
| dm5_authorize_nodes | 10 |

DO_NOT honored: no execution order, no implementation, no state machine, no
dependency edges were inferred; relations are entity<->statement links only.

TERMINATION: all dm8 Authority/Role/Validator/Gate entities + dm4c/dm5 authority-subject tokens processed; every field entry is a verbatim statement containing the entity name
