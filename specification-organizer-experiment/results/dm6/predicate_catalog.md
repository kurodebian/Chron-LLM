# DM6 Predicate Catalog

Date: 2026-11-23 | Lexical adjudication over kernel IR evidence; no implementations, no code, no inferred behavior/order/dependencies.

## Method
Nodes grouped by verbatim DM3 predicate token. Per-node SEMANTIC_STATUS by documented lexical rule:
- must_not: forbidden marker (してはならない|禁止) in assertion -> EXPLICIT, else AMBIGUOUS
- authorize: authority scope marker present -> PARTIAL (scope explicit in evidence; runtime enforcement/state semantics absent, not invented)
- must: evaluative-ambiguity marker (安全|適切|妥当|十分|合理|過度|明確) -> AMBIGUOUS, else PARTIAL
- defines: UNDEFINED — declarative definition, execution semantics absent
Predicate status = worst status across nodes. Classification = dominant node classification (DM4C-derived rule).

Every predicate traces to source nodes / steps / supporting facts / evidence phrases
(predicate_inventory.json). No node lacks provenance.

## PRED-001 — token `authorize`
- occurrence_count: 10  classification: authorization  SEMANTIC_STATUS: AMBIGUOUS
- classification distribution: {"authorization": 10}
- node status distribution: {"AMBIGUOUS": 1, "PARTIAL": 9}
- source nodes: 10 (see predicate_inventory.json for full list)
- source steps: 11 distinct
- supporting facts: 11
- distinct evidence phrases: 10

## PRED-002 — token `must`
- occurrence_count: 4  classification: authorization  SEMANTIC_STATUS: AMBIGUOUS
- classification distribution: {"authorization": 2, "safety": 1, "unknown": 1}
- node status distribution: {"AMBIGUOUS": 1, "PARTIAL": 3}
- source nodes: 4 (see predicate_inventory.json for full list)
- source steps: 4 distinct
- supporting facts: 4
- distinct evidence phrases: 4

## PRED-003 — token `must_not`
- occurrence_count: 66  classification: prohibition  SEMANTIC_STATUS: EXPLICIT
- classification distribution: {"prohibition": 66}
- node status distribution: {"EXPLICIT": 66}
- source nodes: 66 (see predicate_inventory.json for full list)
- source steps: 52 distinct
- supporting facts: 66
- distinct evidence phrases: 66

