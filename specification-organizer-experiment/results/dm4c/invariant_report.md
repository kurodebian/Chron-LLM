# DM4c Invariant System Extraction Report

Date: 2026-11-23 | Deterministic lexical extraction; no LLM inference.

## Inputs
- results/dm3/dm3_fact_inventory.json (402 facts, 12463 holds)
- results/dm4/dm4_actor_resolution.json, results/dm4/dm4_actor_adjudication.json (context only)

FOCUS honored: actor-independent extraction; unresolved actors ignored;
actor fields were never read during derivation.

## Method
- Source types: Requirement / Prohibition / Definition / Authorization (378 facts).
  DependencyFact (24 facts) excluded — dependency inference forbidden.
- Dedup: normalized identical assertions merged; source_steps and supporting_facts aggregated.
- CLASSIFY: lexical marker table, first-match-wins; fact_type default fallback.
- ENFORCE: lexical priority runtime > human_review > compile_time > audit; default audit_only.
- Confidence: most conservative among supporting facts.

## Metrics
| metric | value |
|---|---|
| invariant_count | 376 |
| cluster_count | 264 |
| runtime_enforceable | 77 |
| compile_time_enforceable | 3 |
| audit_only | 157 |
| human_review_required | 139 |

Class distribution: {"I2 Consistency": 5, "I3 Authority": 287, "I4 Safety": 67, "I5 Provenance": 4, "I7 Determinism": 2, "I8 Validation": 11}

Confidence distribution: {"high": 82, "low": 19, "medium": 275}

Termination: all DM3 facts processed (invariant sources + excluded accounted) — 402/402 facts accounted, verified in-script.

## Kernel-ready invariants
80 invariants enforceable by deterministic kernel checks
(runtime_enforced + compile_time_enforceable). See invariant_inventory.json
(enforcement field) for IDs.

## LISP IR readiness
Invariants are single-assertion predicates over canonical records/operations
(commit discipline, authority boundaries, digest binding, determinism,
prohibition gates) with source_steps + supporting_facts + evidence — directly
codifiable as SBCL predicate forms in the R1 kernel invariant set. audit_only
(157) invariants are post-hoc provenance checks, not kernel
gates; human_review_required (139) invariants must stay
outside kernel enforcement as review obligations.

## Limits
- Classification/enforcement are lexical markers over the evidence text; the
  class label reflects the dominant explicit vocabulary, not semantic judgment.
- No causal/dependency edges are asserted; cross-step identity is assertion-text
  equality, not paraphrase matching.
