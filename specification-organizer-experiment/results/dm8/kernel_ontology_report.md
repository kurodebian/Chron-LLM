# DM8 Kernel Ontology Report

Date: 2026-11-23

## Metrics
| metric | value |
|---|---|
| entity_count | 231 |
| artifact_count | 2 |
| state_count | 1 |
| authority_count | 10 |
| role_count | 6 |
| validator_count | 1 |
| gate_count | 2 |

Type breakdown: {"Artifact": 2, "Authority": 10, "Gate": 2, "Role": 6, "State": 1, "Unresolved": 209, "Validator": 1}

## Predicate analysis (DM5 IR assertions)
| predicate | required_entity_types | required_state_types | required_authority_types |
|---|---|---|---|
| must_not | Artifact, Authority, Role, State, Unresolved | S2 AuthorizationState | AUTHORITY_RULE_UNRESOLVED |
| authorize | Artifact, Gate, Role, Unresolved | - | - |
| must | Role, Unresolved | - | - |

TERMINATION: all dm3 facts / dm4c assertions / dm5 IR assertions / dm7 tokens scanned.

## Readiness
- Authority model: authority-typed entities are 10; authority semantics
  (grant/revoke contracts) remain undefined in evidence — vocabulary exists, model does not.
- State model: 1 State-typed entities (DM7 class + adjacent statehood word);
  transitions absent (DO_NOT honored). Most DM7 tokens stay Unresolved here because statehood
  is not lexically adjacent — state typing is conservative, and DM7-derived typing is lexical
  evidence, not semantic adjudication (known artifact: LLM typed State via DM7 S2 chain +
  adjacent 状態 in delegation clauses; LLM is an actor per DM4 lineage).
- Executable kernel: ontology is a vocabulary layer; entity contracts, state transitions and
  enforcement semantics are still undefined -> not executable-ready.
