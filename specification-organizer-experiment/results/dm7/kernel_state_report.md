# DM7 Kernel State Vocabulary Report

Date: 2026-11-23

## Metrics
| metric | value |
|---|---|
| state_count | 31 |
| explicit_state_count | 12 |
| unknown_state_count | 19 |
| states_used_by_must_not | 23 |
| states_used_by_authorize | 9 |
| states_used_by_must | 0 |

Classification: {"S2 AuthorizationState": 8, "S3 ValidationState": 3, "S5 ReviewState": 1, "S6 Unknown": 19}

## Predicate/state matrix (first 10 tokens; full matrix in kernel_state_inventory.json)
| predicate | ACCEPTED_WITH_EXPLICIT_LIMITATIONS, API, ATOMIC_SCOPE, AUTHORITY_RULE_UNRESOLVED, CCC-GATE-E, CCI-OPEN-08, CPD-OPEN-03, DRA-OPEN-14, DURABLE, ECL-OPEN-11 |
|---|---|
| must_not | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| authorize | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| must | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

TERMINATION: all kernel IR assertions/evidence phrases scanned — every cited node verified present in kernel_ir.lisp.

## Readiness for state machine extraction
Vocabulary enumeration is complete with provenance, but explicit classification is
12/31; transitions are NOT recorded (DO_NOT honored), so a
state machine cannot be extracted from this inventory alone. Explicit-state tokens are
the only candidates for machine extraction; S6 tokens need semantic adjudication first.

CAVEAT (upper bound, not adjudication): the extraction rule captures any uppercase
identifier run, so tokens include non-state identifiers (LLM = actor, STEP-99 = step
reference, ticket/gate IDs like DRA-OPEN-14, T145-009, VDL-T-16). Lexical classification
reflects context words in the phrase, not verified statehood — explicit_state_count is
an upper bound. Which tokens are genuine kernel states requires semantic adjudication,
which this phase does not perform.
