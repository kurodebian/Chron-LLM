# DM5 Kernel IR Generation Report

Date: 2026-11-23 | Deterministic generation; no inference.

## Input / Filter
results/dm4c/invariant_inventory.json, enforcement filter runtime_enforced +
compile_time_enforceable. Source count 80 == expected 80.

## IR
results/dm5/kernel_ir.lisp — pure readable CL data, one node form per invariant:
`(invariant|requirement|prohibition|validation-rule :id :class :enforcement
:predicate :assertion :evidence-phrase :hook :source-step(s)
:evidence-hash(es) :supporting-facts)`.

Node kind mapping: ProhibitionFact -> prohibition (66),
RequirementFact -> requirement (4),
class I8 Validation -> validation-rule (1),
Authorization/Definition -> invariant (9).

## Provenance constraint
Every node carries source step(s), supporting fact(s), verbatim evidence phrase
and evidence hash(es). No node exists without provenance — SBCL validated:
This is SBCL 2.2.9.debian, an implementation of ANSI Common Lisp. | More information about SBCL is available at <http://www.sbcl.org/>. |  | SBCL is free software, provided as is, with absolutely no warranty. | It is mostly in the public domain; some portions are provided under | BSD-style licenses.  See the CREDITS and COPYING files in the | distribution for more information. | PARSED-FORMS: 80 | KINDS-OK: T | PROVENANCE-OK: T

## Predicate policy
:predicate holds ONLY the verbatim DM3 predicate token; :hook declares a kernel
implementation slot per invariant id. Predicate bodies are NOT fabricated
(DO_NOT: infer missing predicates). 80 hooks await kernel-side implementation.

## Metrics
| metric | value |
|---|---|
| ir_nodes | 80 |
| runtime_rules | 77 |
| compile_time_rules | 3 |
| unmapped_invariants | 0 |

VERIFY: ir_count (80) == source_invariant_count (80) — enforced
in-script before manifest write. TERMINATION: all 80 kernel-ready invariants processed.

## Remaining blockers before executable kernel
1. 80 predicate bodies unimplemented (hook slots; text->predicate semantics
   needs adjudication, which inference must not supply).
2. No state vocabulary: assertions reference states (ACCEPTANCE_SUSPENDED etc.)
   but the kernel state model is undefined — inferring it is forbidden.
3. No execution order / dependencies among nodes by design; dispatcher policy
   must be authored separately.
4. audit_only (157) and human_review_required (139) DM4C invariants are outside
   kernel IR by filter; they belong to audit and review layers.
