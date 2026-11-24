# Code Generation Gap Analysis — What DM2 Does Not Contain (2026-11-23)

DESIGN_ONLY. Gaps are measured absences, not opinions. Each gap lists the
evidence for its existence and the minimum information required to close it.

Target reference: code generation would land in the CAE layer
(chron-llm-causal cae-schema.yaml v2.1.0-D), which defines machine-checkable
Condition {variable, op ∈ [EQ,NEQ,GT,LT,GTE,LTE,CONTAINS,IS_TRUE,IS_FALSE],
value}, actions [commit, reject, defer, retry, retry-penalty, abort], and
edge types [CAUSAL, DEPENDS_ON, REFINES, IMPLEMENTS]. DM2 has no fields that
fill those slots deterministically.

G1 Semantic — CLOSE PARTIALLY
Evidence: 12 records semantic_kind=Unclassified; 12 records resolution.status=
ambiguous; record granularity = whole step blocks (STEP-120: 1581 lines,
semantic_evidence.lines = [16710, 18290] only); a single kind per record while
block text mixes normative classes (STEP-194 phrases carry 5 distinct
prohibition sentences under one Requirement kind).
Missing for codegen: sub-unit fact inventory (one fact per rule, not per block),
fact-level kind/modality, adjudication outcomes for the 24 unresolved records.
Minimum fix: DM3 fact extractor + adjudication queue; no DM2 mutation.

G2 Dependency — CLOSE NOT POSSIBLE FROM DM2 ALONE
Evidence: no dependency field in record schema; 65/226 records contain cross-step
references but zero direction markers; alphabetic variants (1a/1b, 218a/218b)
make reference targets ambiguous.
Missing: directed edges with adjudicated direction and typed relation
(CAUSAL / DEPENDS_ON / REFINES / IMPLEMENTS).
Minimum fix: reference extraction (deterministic) + direction adjudication pass
(human or rule-table with cited evidence).

G3 State Machine — NOT PRESENT
Evidence: semantic_kind distribution over 226 records: State=1, Event=0,
Exception=0. Sampled records describe transition RECORDING requirements
(transition source/target/actor/rationale/evidence/version must be recorded)
but contain no transition table, no state enum, no guard conditions.
Missing: state set, transition relation, guards, lifecycle owners.
Minimum fix: dedicated state-layer extraction from governance prose is NOT
deterministic; requires either upstream spec with explicit state tables or
adjudicated state definitions. Do not generate a state machine from DM2.

G4 Authority — NOT PRESENT IN DM2 STRUCTURE
Evidence: record schema has no authority field; the adjacent chron-llm-causal
phase6 audit units carry authority_class ("Canonical") — DM2 does not.
Authority actors appear only in prose (STEP-209 routes conflicts to STEP-196
adjudication; STEP-218a requires authority-based adjudication; STEP-120 defines
MUST/MUST NOT norm classes without stating who enforces them).
Missing: authority_class per fact, enforcer identity, adjudication routing table.
Minimum fix: authority layer keyed to named adjudicator steps validated against
the ledger; authority edges stay LOW-MEDIUM confidence until adjudicated.

G5 Execution Order — NOT DERIVABLE
Evidence: line_start/line_end give corpus document order (deterministic but
documentary); steps are normative contracts, not program statements; no
parallelism, retry, timeout, or scheduling attributes in any record field;
docs/ir/09-runtime-scheduling.spec is the target layer that DM2 does not feed.
Missing: execution DAG (distinct from document order), concurrency model,
failure/retry policy per operation.
Minimum fix: execution order must be composed from adjudicated dependency
edges (G2), not step numbering. Until G2 closes, ordering stays informational.

G6 Runtime Constraints — NOT MACHINE-CHECKABLE
Evidence: constraint content lives in evidence_phrase natural language; the CAE
Condition predicate language exists as target (variable/op/value enum above)
but nothing in DM2 fills variable, op, or value deterministically; no units,
thresholds, resource limits, or time bounds appear as structured fields.
Missing: typed predicates (variable, op, value), units/thresholds, enforcement
hooks.
Minimum fix: predicate binding pass mapping evidence phrases to CAE Conditions
— requires human/rule-table adjudication per phrase; automated binding from
Japanese prose is not deterministic and would violate NO_SPECULATION.

## Readiness estimate (measured coverage, no optimism)
- prohibitions: HIGH (19 records, field-deterministic class assignment;
  content granularity blocked by G1)
- invariant candidates: MEDIUM (kind+scope deterministic; predicates blocked
  by G6)
- requirement/constraint emission: MEDIUM (blocked by G1 granularity)
- dependency edges: LOW-MEDIUM (references detectable, direction blocked by G2)
- authority: LOW (no structural field, G4)
- state machine: NONE (G3 — not present at all)
- execution order: NONE from numbering alone (G5)
- executable code generation: NOT READY — zero gaps closed at the predicate
  level; IR-level (facts + provenance) generation IS ready today under the
  mapping design (dm2_to_ir_mapping.md), with the 24 unresolved records held.

Blocking information still missing (consolidated): sub-unit fact inventory;
adjudication outcomes for 12 ambiguous + 12 Unclassified records; directed
dependency edges; authority_class + enforcer identities; state set + transition
tables; execution DAG; typed predicates (variable/op/value per constraint).
