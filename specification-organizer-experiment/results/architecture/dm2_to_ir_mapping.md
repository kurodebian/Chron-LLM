# DM2 → IR Mapping Design (2026-11-23)

DESIGN_ONLY; deterministic mapping, no implementation. Every target shape cited
below was verified in this repo:
- CAUSAL_FACT layer: chron-llm-causal CAE schema (cae-schema.yaml v2.1.0-D):
  edge types [CAUSAL, DEPENDS_ON, REFINES, IMPLEMENTS];
  causal_master_graph_v2.json node types {invariant:7, function:2, operation:2,
  type_def:2, component:1}, morphism types {invariant:6, dependency:2,
  authority_boundary:1, constraint:1, defines:1}; nodes carry
  {id, global_id, local_id, type, name, description, properties}, edges carry
  {id, from, to, pipeline, morphism_type, guard_invariant, delta_level}.
- LISP_IR layer: runtime/r1/core.lisp — candidate = plist
  (:id :source :intent :payload :metadata :constraints :read-only); invariant
  form (invariant :category :code :recoverable); metadata plist keys observed:
  :causal-parent, :expected-clock, :candidate-id, :discontinuity.
- CHRON_DSL: the forms (requirement ...) (constraint ...) (prohibition ...)
  (depends ...) (precondition ...) (postcondition ...) (invariant ...) are
  NOT present anywhere in the repo as a parser. Only (invariant ...) exists as
  an r1 constructor. The DSL surface below is PROPOSED design; its render rules
  are keyed strictly to DM2 field values so rendering is deterministic and
  reversible.

## Stage 1: DM2_RECORD → CAUSAL_FACT
Fact extraction guard (all must hold, else NO FACT — MISSING_EVIDENCE != PASS):
1. resolution.status == resolved (else route to adjudication queue)
2. semantic_kind != Unclassified
3. every semantic_evidence.phrases entry is a substring of source_text
   (validator already guarantees; re-checked at extraction)
4. modality != none → descriptive records produce facts of type "definition"
   or "description" only, never normative facts

Fact table (measured field values → CAE-compatible fact):
| semantic_kind | modality | scope | fact.type | CAE morphism |
|---|---|---|---|---|
| Requirement | must/required | system-wide/global | invariant-candidate | invariant |
| Requirement | prohibited | any | prohibition | constraint |
| Constraint | must/required | system-wide/global | invariant-candidate | invariant |
| Constraint | must/required | component-specific/local | constraint | constraint |
| Constraint | prohibited | any | prohibition | constraint |
| Definition | any | any | type_def | defines |
| Procedure | should/required | any | operation | dependency (cross-step refs) |
| State | any | any | operation (lifecycle) | CAUSAL (transition table MISSING) |
| Description | none | any | component (context only) | none |
| Heading/Event/Exception | — | — | none (0 records measured, except Heading=0) | — |

Fact provenance fields (required on every fact): unit_id, record_sha256 (from
dm2_baseline_digests_2026-11-23.json), line_start/line_end, evidence_phrase,
provenance_class ∈ {model-lineage, reconstruction} (9 reconstruction-class
facts flagged lower-confidence).

## Stage 2: CAUSAL_FACT → LISP_IR
Render rules (r1 core.lisp vocabulary, no new constructors):
- prohibition / invariant-candidate →
  (invariant :category <scope> :code <fact-id> :recoverable nil)
  placed in candidate :constraints
- dependency fact → candidate :metadata (:causal-parent <referenced step id>)
  only when the reference direction was adjudicated (see DM3 report RISK);
  unadjudicated references stay in :metadata (:reference <id>) — inert
- type_def → candidate payload = definition text, :intent :memory-write with
  :memory-ref required (r1 semantic violation rule enforces this)
- candidate :id = integer from DM3 sequence; :source ∈ r1 +sources+ enum;
  :payload = evidence_phrase (never whole source_text — granularity rule)
- provenance carried as metadata plist: (:unit-id <mdsu…> :record-sha256
  <hex> :line-start N :line-end M :provenance-class <class>)

## Stage 3: LISP_IR → CHRON_DSL (proposed surface)
Render keyed on fact type + the five DM2 source fields
(semantic_kind, modality, scope, resolution, evidence_phrase):

- requirement: (requirement <fact-id> :scope <scope> :modality <modality>
    :when "<evidence_phrase>" :unit "<unit_id>")
    from Requirement × must/required × resolved
- prohibition: (prohibition <fact-id> :scope <scope>
    :forbid "<evidence_phrase>" :unit "<unit_id>")
    from modality == prohibited × resolved
- constraint: (constraint <fact-id> :scope <scope>
    :predicate "<evidence_phrase>" :unit "<unit_id>")
    from Constraint × must/required × resolved × scope local/component-specific
- invariant: (invariant <fact-id> :category <scope> :code <fact-id>
    :recoverable nil :unit "<unit_id>")
    from invariant-candidate facts (direct r1 passthrough)
- depends: (depends <unit_id> <target_unit_id> :direction <dir>
    :adjudicated <true|false>)
    from dependency facts; :direction REQUIRED, :adjudicated false edges are
    informational and MUST NOT gate execution
- precondition: (precondition <op-id> "<conditional antecedent>"
    :unit "<unit_id>") — renderable ONLY after DM3 sub-unit extraction
    resolves antecedent→operation binding (currently LOW confidence, blocked)
- postcondition: (postcondition <op-id> "<assertion>" :unit "<unit_id>") —
    renderable ONLY after machine-checkable predicate exists (blocked, gap G6)

Non-emitting states (hard NO-GO): resolution.status ∈ {ambiguous} (12 records),
semantic_kind == Unclassified (12 records), modality none on normative kinds.
These route to an adjudication queue (same discipline as dm2 gate: missing or
ambiguous evidence never becomes a PASS fact).

## Determinism guarantees
- Every DSL string's slots come from record fields or record_sha256 — no
  generation, no paraphrase; evidence_phrase copied verbatim.
- Mapping is a table, not heuristics at render time; fact selection happens in
  Stage 1 with the four guards.
- Reversibility: every fact and DSL form carries unit_id + record sha, so any
  IR node can be traced back to the frozen baseline digest inventory.
