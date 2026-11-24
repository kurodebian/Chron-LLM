# DM10 Kernel State Model Report

Date: 2026-11-24

## Metrics
| metric | value |
|---|---|
| candidate_tokens | 31 |
| verified_states | 16 |
| rejected_tokens | 15 |
| states_with_entry_conditions | 6 |
| states_with_exit_conditions | 2 |
| class_distribution | {"S2 Authorization": 6, "S6 GateResult": 5, "S7 Other": 2, "S3 Validation": 3} |
| reject_reason_distribution | {"R-DM8-TYPE": 1, "R-MARKER-ABSENT": 9, "R-DM7-CAVEAT": 5} |
| termination | all 31 DM7 candidate tokens classified (verified + rejected == candidates) |

## State classes

| class | count | states |
|---|---|---|
| S6 GateResult | 5 | CCC-GATE-E, GATED, IRC-G-R, NOT_EXECUTED, PASS |
| S3 Validation | 3 | EXCLUSIVE, REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE, STALE_USE_NOT_DETECTED |
| S2 Authorization | 6 | ACCEPTED_WITH_EXPLICIT_LIMITATIONS, AUTHORITY_RULE_UNRESOLVED, OI-209-04, OPERATIONALLY_REACHABLE, TRUSTED, UNASSESSED |
| S7 Other | 2 | ECL-OPEN-11, FAILED |

## Authority-state matrix (dm9 authority entities named verbatim in state evidence)

| state | authority entity | dm9 class | statement |
|---|---|---|---|
| ACCEPTED_WITH_EXPLICIT_LIMITATIONS | 主体 | A6 Undefined | DM4C-00076 |
| AUTHORITY_RULE_UNRESOLVED | AUTHORITY | A6 Undefined | DM4C-00276 |
| AUTHORITY_RULE_UNRESOLVED | AUTHORITY_RULE_UNRESOLVED | A6 Undefined | DM4C-00276 |
| AUTHORITY_RULE_UNRESOLVED | 主体 | A6 Undefined | DM4C-00276 |
| CCC-GATE-E | AUTHORIZATION | A6 Undefined | DM4C-00144 |
| CCC-GATE-E | CCC-GATE-E | A6 Undefined | DM4C-00144 |
| CCC-GATE-E | 主体 | A6 Undefined | DM4C-00144 |
| CCC-GATE-E | 報告主体 | A6 Undefined | DM4C-00144 |
| ECL-OPEN-11 | 主体 | A6 Undefined | DM4C-00160 |
| EXCLUSIVE | 主体 | A6 Undefined | DM4C-00163 |
| EXCLUSIVE | 実行主体 | A4 Execution Authority | DM4C-00163 |
| FAILED | システム | A6 Undefined | DM4C-00316 |
| GATED | GATED | A6 Undefined | DM4C-00320 |
| GATED | 主体 | A6 Undefined | DM4C-00320 |
| IRC-G-R | 主体 | A6 Undefined | DM4C-00068 |
| IRC-G-R | 承認主体 | A3 Review Authority | DM4C-00068 |
| NOT_EXECUTED | システム | A6 Undefined | DM4C-00316 |
| OI-209-04 | 主体 | A6 Undefined | DM4C-00172 |
| OI-209-04 | 承認主体 | A3 Review Authority | DM4C-00172 |
| OPERATIONALLY_REACHABLE | システム | A6 Undefined | DM4C-00333 |
| PASS | AUTHORIZATION | A6 Undefined | DM4C-00269 |
| PASS | 主体 | A6 Undefined | DM4C-00269 |
| PASS | 認可主体 | A6 Undefined | DM4C-00269 |
| REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE | システム | A6 Undefined | DM4C-00086 |
| STALE_USE_NOT_DETECTED | システム | A6 Undefined | DM4C-00087 |
| TRUSTED | 主体 | A6 Undefined | DM4C-00310 |
| UNASSESSED | システム | A6 Undefined | DM4C-00373 |

## Classification vs DM7 forward

| state | dm7 forward | dm10 class |
|---|---|---|
| ACCEPTED_WITH_EXPLICIT_LIMITATIONS | S6 Unknown | S2 Authorization |
| AUTHORITY_RULE_UNRESOLVED | S2 AuthorizationState | S2 Authorization |
| CCC-GATE-E | S6 Unknown | S6 GateResult |
| ECL-OPEN-11 | S6 Unknown | S7 Other |
| EXCLUSIVE | S3 ValidationState | S3 Validation |
| FAILED | S6 Unknown | S7 Other |
| GATED | S6 Unknown | S6 GateResult |
| IRC-G-R | S2 AuthorizationState | S6 GateResult |
| NOT_EXECUTED | S6 Unknown | S6 GateResult |
| OI-209-04 | S2 AuthorizationState | S2 Authorization |
| OPERATIONALLY_REACHABLE | S2 AuthorizationState | S2 Authorization |
| PASS | S3 ValidationState | S6 GateResult |
| REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE | S3 ValidationState | S3 Validation |
| STALE_USE_NOT_DETECTED | S6 Unknown | S3 Validation |
| TRUSTED | S2 AuthorizationState | S2 Authorization |
| UNASSESSED | S6 Unknown | S2 Authorization |

## Preserved contradictions (verbatim, not adjudicated)

- UNASSESSED passes the statehood test (実在状態, 解除条件), yet its own evidence statement forbids treating it as an existing system state: 「上記の `UNASSESSED` 等を既存システムの実在状態とみなしてはならない」 (DM4C-00373).
- RESET_EFFECT_VERIFIED is rejected although its name asserts a validation result: the only marker hit lies inside the quoted token name itself (R-SELF-NAME hygiene); its evidence statement (DM4C-00321) contains no independent statehood wording.
- dm8 types LLM as State (adjacency artifact); dm7 caveat and dm4 resolution name it as an actor. DM10 rejects via R-DM7-CAVEAT; the dm8 typing contradiction is preserved verbatim.
- ECL-OPEN-11 and OI-209-04 carry ticket-ID names yet contain explicit condition/authorization-result markers in their evidence rows; they pass the mechanical candidate test and are recorded, not adjudicated away.
- FAILED and NOT_EXECUTED cite the SAME statement (DM4C-00316). Under R-SELF-NAME the word FAILED is independent wording inside NOT_EXECUTED's evidence but self-name inside FAILED's, so NOT_EXECUTED gets gate markers and FAILED does not; the asymmetry is a lexical artifact, preserved not harmonized.
- UNASSESSED is the only state with both entry and exit condition statements, and both come from the same sentence that denies these tokens are real existing states (DM4C-00373).

## Readiness for state machine extraction

16 verified states carry provenance-backed evidence statements, authority scope, and explicit entry/exit conditions where stated (entry: 6, exit: 2). Transition statements are NOT present in kernel IR evidence; predicates used are authorize (6 states), must_not (11 states); 1 state has both entry and exit conditions, and its conditions come from a sentence that denies the token is a real existing state. No transition statements, workflow/order/grant-revoke semantics exist in evidence. A state machine cannot be extracted from this model alone.

## Recommended DM11 phase

DM11_TRANSITION_EVIDENCE_INVENTORY — verbatim inventory of explicit transition/lifecycle statements in dm3 facts, dm4c invariants, and dm8 chains (e.g. DM4C-00320 「Commit 状態遷移」, DM4C-00215 「移行」), keyed by DM10 state ids; do not construct transitions, workflows, or dispatcher order. Keep S7/ticket-named states and UNASSESSED as unresolved pending semantic adjudication.
