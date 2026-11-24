# DM7 Kernel State Vocabulary Catalog

Date: 2026-11-23 | Lexical extraction from DM5 IR evidence; no inferred transitions/dependencies/order/behaviors/semantics.

## Extraction rule
State token = uppercase identifier run `[A-Z][A-Z0-9_-]*[A-Z0-9]` (len >= 3) in assertion/evidence text; case+whitespace normalized; deduplicated. Lowercase-initial names (files, prose concepts) are not state tokens under this rule.
Note: the rule also captures non-state identifiers (actor names, ticket IDs, step refs);
classification records lexical context support only — statehood is not adjudicated here.

## Classification rule
ONLY IF EXPLICITLY SUPPORTED, else S6 Unknown:
- self-name: VALIDATION->S3, AUTHORIZATION->S2, FREEZE->S4, REVIEW/AUDIT->S5
- context markers in occurrence phrase (single class wins); contradictory support -> S6 (conflicts frozen, not adjudicated)

## States (31)
| token | occurrences | class | predicates | steps |
|---|---|---|---|---|
| ACCEPTED_WITH_EXPLICIT_LIMITATIONS | 1 | S6 Unknown | must_not | 1 steps |
| API | 1 | S6 Unknown | must_not | 1 steps |
| ATOMIC_SCOPE | 1 | S6 Unknown | must_not | 1 steps |
| AUTHORITY_RULE_UNRESOLVED | 1 | S2 AuthorizationState | must_not | 1 steps |
| CCC-GATE-E | 1 | S6 Unknown | authorize | 1 steps |
| CCI-OPEN-08 | 1 | S6 Unknown | must_not | 1 steps |
| CPD-OPEN-03 | 1 | S6 Unknown | must_not | 1 steps |
| DRA-OPEN-14 | 1 | S2 AuthorizationState | authorize | 1 steps |
| DURABLE | 1 | S6 Unknown | must_not | 1 steps |
| ECL-OPEN-11 | 1 | S6 Unknown | must_not | 1 steps |
| EVENT_EMITTED | 1 | S6 Unknown | must_not | 1 steps |
| EXCLUSIVE | 1 | S3 ValidationState | authorize | 1 steps |
| FAILED | 1 | S6 Unknown | must_not | 1 steps |
| GATED | 1 | S6 Unknown | authorize | 1 steps |
| ID | 2 | S6 Unknown | must_not | 1 steps |
| IRC-G-R | 1 | S2 AuthorizationState | authorize | 1 steps |
| LLM | 2 | S2 AuthorizationState | must_not | 2 steps |
| NFA-REQ-003 | 1 | S5 ReviewState | must_not | 1 steps |
| NOT_EXECUTED | 1 | S6 Unknown | must_not | 1 steps |
| OI-209-04 | 1 | S2 AuthorizationState | authorize | 1 steps |
| OPERATIONALLY_REACHABLE | 1 | S2 AuthorizationState | must_not | 1 steps |
| PASS | 3 | S3 ValidationState | authorize, must_not | 3 steps |
| RESET_EFFECT_VERIFIED | 1 | S6 Unknown | must_not | 1 steps |
| REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE | 1 | S3 ValidationState | must_not | 1 steps |
| STALE_USE_NOT_DETECTED | 1 | S6 Unknown | must_not | 1 steps |
| STEP-99 | 1 | S2 AuthorizationState | must_not | 1 steps |
| STI-176-02 | 1 | S6 Unknown | must_not | 1 steps |
| T145-009 | 1 | S6 Unknown | authorize | 1 steps |
| TRUSTED | 1 | S2 AuthorizationState | must_not | 1 steps |
| UNASSESSED | 1 | S6 Unknown | must_not | 1 steps |
| VDL-T-16 | 1 | S6 Unknown | authorize | 1 steps |

Explicit: 12 | Unknown: 19
Full per-occurrence provenance: kernel_state_inventory.json
