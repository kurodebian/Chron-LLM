# DM10 State Catalog

| state_id | state_name | class | statehood groups | source_nodes | source_steps | authority scope | entry | exit |
|---|---|---|---|---|---|---|---|---|
| DM10-001 | ACCEPTED_WITH_EXPLICIT_LIMITATIONS | S2 Authorization | authorization result, condition | DM4C-00076 | STEP-79 | 主体(A6 Undefined) | 1 | 0 |
| DM10-002 | AUTHORITY_RULE_UNRESOLVED | S2 Authorization | authorization result | DM4C-00276 | STEP-99 | AUTHORITY(A6 Undefined), AUTHORITY_RULE_UNRESOLVED(A6 Undefined), 主体(A6 Undefined) | 0 | 0 |
| DM10-003 | CCC-GATE-E | S6 GateResult | authorization result, state | DM4C-00144 | STEP-143 | AUTHORIZATION(A6 Undefined), CCC-GATE-E(A6 Undefined), 主体(A6 Undefined), 報告主体(A6 Undefined) | 0 | 0 |
| DM10-004 | ECL-OPEN-11 | S7 Other | condition | DM4C-00160 | STEP-86 | 主体(A6 Undefined) | 0 | 1 |
| DM10-005 | EXCLUSIVE | S3 Validation | authorization result, validation result | DM4C-00163 | STEP-181 | 主体(A6 Undefined), 実行主体(A4 Execution Authority) | 1 | 0 |
| DM10-006 | FAILED | S7 Other | state | DM4C-00316 | STEP-128 | システム(A6 Undefined) | 0 | 0 |
| DM10-007 | GATED | S6 GateResult | authorization result, condition, state, validation result | DM4C-00320 | STEP-28 | GATED(A6 Undefined), 主体(A6 Undefined) | 0 | 0 |
| DM10-008 | IRC-G-R | S6 GateResult | authorization result, condition, gate outcome | DM4C-00068 | STEP-128 | 主体(A6 Undefined), 承認主体(A3 Review Authority) | 1 | 0 |
| DM10-009 | NOT_EXECUTED | S6 GateResult | gate outcome, state | DM4C-00316 | STEP-128 | システム(A6 Undefined) | 0 | 0 |
| DM10-010 | OI-209-04 | S2 Authorization | authorization result | DM4C-00172 | STEP-209 | 主体(A6 Undefined), 承認主体(A3 Review Authority) | 0 | 0 |
| DM10-011 | OPERATIONALLY_REACHABLE | S2 Authorization | validation result | DM4C-00333 | STEP-71 | システム(A6 Undefined) | 1 | 0 |
| DM10-012 | PASS | S6 GateResult | authorization result, gate outcome, validation result | DM4C-00116, DM4C-00117, DM4C-00269 | STEP-145, STEP-146, STEP-147 | AUTHORIZATION(A6 Undefined), 主体(A6 Undefined), 認可主体(A6 Undefined) | 2 | 0 |
| DM10-013 | REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE | S3 Validation | state, validation result | DM4C-00086 | STEP-83 | システム(A6 Undefined) | 0 | 0 |
| DM10-014 | STALE_USE_NOT_DETECTED | S3 Validation | validation result | DM4C-00087 | STEP-127 | システム(A6 Undefined) | 0 | 0 |
| DM10-015 | TRUSTED | S2 Authorization | condition, validation result | DM4C-00310 | STEP-57 | 主体(A6 Undefined) | 0 | 0 |
| DM10-016 | UNASSESSED | S2 Authorization | condition, state | DM4C-00373 | STEP-162b | システム(A6 Undefined) | 1 | 1 |

## Rejected tokens

| token | reason | detail |
|---|---|---|
| API | R-DM8-TYPE | dm8 entity_type = Artifact |
| ATOMIC_SCOPE | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| CCI-OPEN-08 | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| CPD-OPEN-03 | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| DRA-OPEN-14 | R-DM7-CAVEAT | DM7 report caveat: ticket ID |
| DURABLE | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| EVENT_EMITTED | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| ID | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| LLM | R-DM7-CAVEAT | DM7 report caveat: 'LLM = actor' |
| NFA-REQ-003 | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| RESET_EFFECT_VERIFIED | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement; markers appear only inside the quoted token name (R-SELF-NAME excluded): validation result |
| STEP-99 | R-DM7-CAVEAT | DM7 report caveat: 'STEP-99 = step reference' |
| STI-176-02 | R-MARKER-ABSENT | no state/status/phase/mode/lifecycle/condition/gate-outcome/freeze/validation-result/authorization-result marker in any explicit evidence statement |
| T145-009 | R-DM7-CAVEAT | DM7 report caveat: ticket ID |
| VDL-T-16 | R-DM7-CAVEAT | DM7 report caveat: ticket ID |
