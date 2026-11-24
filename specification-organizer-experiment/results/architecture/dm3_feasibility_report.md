# DM3 Feasibility Report — Dependency Layer from DM2 (2026-11-23)

DESIGN_ONLY. Evidence base: the 6 sampled records (STEP-1a, STEP-56, STEP-120,
STEP-194, STEP-209, STEP-218a) read this session, plus field-value statistics
over all 226 records measured programmatically. Sample records contain only the
schema fields: unit_id, line_start/end, source_text, semantic_kind,
semantic_evidence{phrases,lines}, semantic_attributes{modality, structural_form,
semantic_strength, semantic_scope}, resolution{status, reason, candidate_kinds}.

Measured distributions (226 records):
- semantic_kind: Requirement 173, Constraint 12, Description 13, Procedure 9,
  Definition 6, State 1, Unclassified 12, Event 0, Exception 0, Heading 0
- modality: must 111, required 55, prohibited 19, none 39, should 2
- scope: system-wide 172, component-specific 36, global 5, local 2, unspecified 11
- strength: strong 168, weak 22, descriptive 19, none 11, definitional 6
- resolution: resolved 214, ambiguous 12
- cross-step references: 65 records mention other step numbers in source_text
  (pattern Step\s+\d+[a-b]?), e.g. STEP-10→{9,11}, STEP-209 phrases cite
  STEP-196 ("STEP-196 による正式裁定を要求する")

Per candidate edge type:

EDGE_TYPE: dependency edges
SOURCE_FIELDS: source_text, semantic_evidence.phrases
DERIVATION_RULE: extract "Step N"/"STEP-N" references from source_text, map to
  unit records via ledger step→unit_id mapping; self-references excluded.
CONFIDENCE: MEDIUM — 65/226 records carry references; reference existence is
  deterministic, but DM2 records no direction (depends-on vs referenced-by).
  STEP-209's explicit "requires STEP-196 adjudication" is a true dependency;
  adjacency references (Step 9/11 in procedure chains) are ambiguous.
RISK: direction misassignment; adjacency-vs-dependency confusion; references to
  alphabetic variants (1a/1b, 218a/218b) resolve to ambiguous targets.

EDGE_TYPE: authority edges
SOURCE_FIELDS: source_text (no authority field exists in the record schema)
DERIVATION_RULE: detect authority vocabulary (権限, 裁定, authority, adjudication)
  with named step/actor targets; STEP-120 defines MUST/MUST NOT norm classes;
  STEP-209/218a route conflicts to authority adjudication.
CONFIDENCE: LOW-MEDIUM — text-detection only; DM2 has no authority_class field
  (the chron-llm-causal phase6 audit units DO carry authority_class, DM2 does not).
RISK: fabricating authority relations the text does not state; adjudicator
  identity (STEP-196 etc.) must be validated against ledger before edge creation.

EDGE_TYPE: state transitions
SOURCE_FIELDS: semantic_kind=State (1 record only), source_text
DERIVATION_RULE: none reliable — sampled records mention transition RECORDING
  requirements ("状態遷移には、遷移元・遷移先・実行主体…を記録する") but contain
  no transition table; Event kind = 0 across all records.
CONFIDENCE: LOW — DM2 describes meta-requirements about state lifecycle,
  not state machines themselves.
RISK: inventing transitions from governance prose.

EDGE_TYPE: preconditions
SOURCE_FIELDS: source_text conditional clauses (〜場合 / 〜とき), modality
DERIVATION_RULE: conditional-antecedent + must/prohibited consequent →
  precondition candidate on the enclosing operation.
CONFIDENCE: MEDIUM for detection (STEP-209 "必須前提が不明な場合…続行してはならない"),
  LOW for typing — the same surface pattern yields preconditions, prohibitions,
  and constraints indistinguishably without sub-unit extraction.
RISK: misclassifying prohibition as precondition; whole-block granularity means
  antecedents attach to the wrong operation.

EDGE_TYPE: postconditions
SOURCE_FIELDS: source_text result/recording clauses (結果は…記録する, 出力…)
DERIVATION_RULE: post-execution assertion patterns + modality.
CONFIDENCE: LOW — only presence detection is deterministic; typed
  postcondition requires machine-checkable predicates that DM2 does not carry.
RISK: over-reading narrative recording requirements as guaranteed effects.

EDGE_TYPE: invariants
SOURCE_FIELDS: semantic_kind=Constraint, semantic_attributes.modality, semantic_scope
DERIVATION_RULE: Constraint kind, or modality in {must, prohibited} with scope
  system-wide/global → invariant candidate; render with r1 invariant form.
CONFIDENCE: MEDIUM — field-based and deterministic for candidates, but the
  predicate body is natural language (see gap G6).
RISK: local prohibitions promoted to global invariants by scope mislabel
  (11 records scope=unspecified).

EDGE_TYPE: prohibitions
SOURCE_FIELDS: semantic_attributes.modality == prohibited (19 records),
  semantic_evidence.phrases (validator enforces phrase substring of source_text)
DERIVATION_RULE: deterministic 1:1 record→prohibition-class; evidence phrases
  carry the prohibition text (〜してはならない).
CONFIDENCE: HIGH for the class assignment; MEDIUM for content granularity.
RISK: a prohibited record may bundle several prohibitions in one unit block
  (STEP-194 phrases show 5 distinct prohibitions); one record ≠ one rule.

EDGE_TYPE: execution ordering
SOURCE_FIELDS: line_start/line_end, ledger step numbering, adjacency references
DERIVATION_RULE: corpus document order is deterministic (line ranges + step
  ids), but document order ≠ execution order; execution edges require the
  dependency layer above.
CONFIDENCE: HIGH for document order, LOW for execution order.
RISK: treating specification order as runtime order; the corpus is normative
  contracts, not an executable program.

## Verdict
DM3 dependency layer is PARTIALLY derivable:
- derivable deterministically today: prohibitions (modality field), invariant
  candidates (kind+scope), document ordering, cross-step reference inventory.
- derivable with risk, needs new DM3 fact layer: dependencies (direction),
  authority, pre/postconditions — all require sub-unit fact extraction because
  record granularity is whole step blocks (STEP-120 = 1581 lines, evidence
  lines only [16710, 18290]).
- NOT derivable from DM2 today: state transitions (State=1, Event=0, Exception=0).
Gate for any DM3 fact: resolution.status == resolved AND evidence phrase
substring-match; ambiguous (12) and Unclassified (12) route to adjudication,
never auto-mapped (MISSING_EVIDENCE != PASS).
