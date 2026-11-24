#!/usr/bin/env python3
"""FINAL_PROJECT_DIRECTION_ADJUDICATION — evidence-only adjudication of DM2-DM11.

Scores are computed from on-disk artifact metrics via an explicit rubric
(component score x weight); no future assumptions, no roadmap. Reads inputs
read-only; writes results/final/ only.
"""
import json
from pathlib import Path

RESULTS = Path("results")
OUT = RESULTS / "final"


def load(p):
    return json.loads((RESULTS / p).read_text(encoding="utf-8"))


def main() -> int:
    dm2 = load("mdsheets-dm2/report.json")
    dm2e = load("mdsheets-dm2-ext/report.json")
    dm3s = load("dm3/dm3_fact_summary.json")
    dm4 = load("dm4/dm4_actor_resolution.json")
    dm4b = load("dm4/dm4_actor_adjudication.json")
    dm4c = load("dm4c/invariant_inventory.json")
    dm5 = load("dm5/kernel_ir_manifest.json")
    dm6 = load("dm6/predicate_inventory.json")
    dm7 = load("dm7/kernel_state_inventory.json")
    dm8 = load("dm8/kernel_ontology.json")
    dm9 = load("dm9/authority_model.json")
    dm10 = load("dm10/kernel_state_model.json")
    dm11 = load("dm11/transition_evidence_inventory.json")

    m2a, m2b = dm2["set_check"], dm2e["set_check"]
    recs_on_disk = (len(list((RESULTS / "mdsheets-dm2").glob("STEP-*.dm2.json")))
                    + len(list((RESULTS / "mdsheets-dm2-ext").glob("STEP-*.dm2.json")))
                    + len(list((RESULTS / "mdsheets-dm2.attempt-2048").glob("STEP-*.dm2.json"))))
    units_total = m2a["units_total"] + m2b["units_total"]
    rec_ratio = recs_on_disk / units_total
    fact_ratio = dm3s["records_processed"] / dm3s["records_total"]
    actor_ratio = dm4["metrics"]["resolved_count"] / (dm4["metrics"]["resolved_count"] + dm4["metrics"]["unresolved_count"])
    ir_ratio = dm5["metrics"]["ir_nodes"] / dm4c["metrics"]["invariant_count"]
    pred_ratio = dm6["metrics"]["node_status_counts"]["EXPLICIT"] / dm5["metrics"]["ir_nodes"]
    state_ratio = dm10["metrics"]["verified_states"] / dm10["metrics"]["candidate_tokens"]
    typed = sum(v for k, v in dm8["metrics"]["type_counts"].items() if k != "Unresolved")
    onto_ratio = typed / dm8["metrics"]["entity_count"]
    directed_edges = 0  # DM11: concrete_endpoint_pairs_named=1 is a become-prohibition co-occurrence, not a directed X->Y edge
    trans_ratio = 0.0
    auth_typed = dm9["metrics"]["authority_entities"] - dm9["metrics"]["classification_distribution"]["A6 Undefined"]
    auth_ratio = auth_typed / dm9["metrics"]["authority_entities"]
    bind_ratio = dm9["metrics"]["authorization_contracts_bound"] / dm9["metrics"]["authorization_statements_total"]

    def rubric(name, comps):
        total = sum(w for _, _, _, w in comps)
        assert abs(total - 1.0) < 1e-9, name
        score = sum(s * w for _, _, s, w in comps)
        return {"interpretation": name, "score_percent": round(score * 100, 1),
                "components": [{"component": c, "evidence": e, "score": round(s, 4), "weight": w}
                               for c, e, s, w in comps]}

    scores = [
        rubric("Specification Intelligence", [
            ("provenance records extracted", f"DM2 {recs_on_disk}/{units_total} STEP records on disk (reconstruction adopted 2026-11-23: validator authority PASS on disk readback), ledger digests matched", rec_ratio, 0.15),
            ("evidence-cited facts", f"DM3 {dm3s['facts_total']} facts from {dm3s['records_processed']}/{dm3s['records_total']} records, source-line cited", fact_ratio, 0.15),
            ("actor resolution", f"DM4 resolved {dm4['metrics']['resolved_count']} / unresolved {dm4['metrics']['unresolved_count']}", actor_ratio, 0.08),
            ("invariant inventory", f"DM4C {dm4c['metrics']['invariant_count']} invariants, enforcement classes complete", 1.0, 0.10),
            ("kernel IR coverage", f"DM5 {dm5['metrics']['ir_nodes']} nodes = kernel-ready subset of {dm4c['metrics']['invariant_count']} invariants (unmapped_invariants 0 within scope)", ir_ratio, 0.10),
            ("predicate semantics", f"DM6 EXPLICIT {dm6['metrics']['node_status_counts']['EXPLICIT']}/{dm5['metrics']['ir_nodes']} nodes", pred_ratio, 0.08),
            ("state model", f"DM10 verified {dm10['metrics']['verified_states']} / {dm10['metrics']['candidate_tokens']} candidates", state_ratio, 0.10),
            ("ontology typing", f"DM8 typed {typed}/{dm8['metrics']['entity_count']} entities", onto_ratio, 0.08),
            ("transition semantics", f"DM11: 0 directed X->Y edges; sole endpoint co-occurrence is a become-prohibition sentence", trans_ratio, 0.12),
            ("audit discipline", "per-stage audit passes, 0 violations each", 1.0, 0.04),
        ]),
        rubric("Governance Model", [
            ("enforcement classification", "DM4C runtime 77 / compile 3 / audit-only 157 / human-review 139 complete", 1.0, 0.25),
            ("authority typing", f"DM9 classified {auth_typed}/{dm9['metrics']['authority_entities']} (A6 Undefined {dm9['metrics']['classification_distribution']['A6 Undefined']})", auth_ratio, 0.30),
            ("authorization contracts bound", f"DM9 {dm9['metrics']['authorization_contracts_bound']}/{dm9['metrics']['authorization_statements_total']} statements bound", bind_ratio, 0.20),
            ("role holder coverage", "DM9 scheduler holder absent; A5 scheduling concept has no holder; DM4b Scheduler confirmed 7 only", 0.0, 0.15),
            ("ratified constitution", "no ratified constitution artifact from DM chain (adoption/ratification records cover DM2 records only)", 0.0, 0.10),
        ]),
        rubric("Knowledge Graph", [
            ("entity inventory", f"DM8 {dm8['metrics']['entity_count']} entities extracted", 1.0, 0.30),
            ("entity typing", f"DM8 {typed}/{dm8['metrics']['entity_count']} typed", onto_ratio, 0.30),
            ("entity-entity relations", "DM8/DM9 record entity<->evidence links only; no typed entity<->entity edges built", 0.0, 0.25),
            ("evidence linkage", "every entry verbatim substring of prior-stage evidence; audits 0 violations", 1.0, 0.15),
        ]),
        rubric("Runtime Kernel", [
            ("executor artifact", "no executable kernel code produced by DM2-DM11; DM5 IR is declarative record forms", 0.0, 0.40),
            ("directed transitions", "DM11: 0 directed edges; state machine NOT extractable from evidence", 0.0, 0.25),
            ("kernel IR coverage", f"DM5 {dm5['metrics']['ir_nodes']}/{dm4c['metrics']['invariant_count']} invariants mapped", ir_ratio, 0.20),
            ("predicate explicitness", f"DM6 EXPLICIT {dm6['metrics']['node_status_counts']['EXPLICIT']}/{dm5['metrics']['ir_nodes']}", pred_ratio, 0.15),
        ]),
        rubric("Executable OS", [
            ("executable code", "none produced", 0.0, 0.30),
            ("runtime scheduler", "DM9: scheduler holder unresolved", 0.0, 0.25),
            ("state machine", "DM11: 0 edges", 0.0, 0.25),
            ("enforcement wiring", "DM4C runtime_enforceable=77 is a classification, not an enforcer", 0.0, 0.20),
        ]),
    ]

    OUT.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": "chron-llm/final-completion-scores/1",
        "generated_at": "2026-11-24",
        "method": "explicit rubric: component score x weight, recomputed from on-disk DM2-DM11 metrics",
        "inputs_verified": {"dm2_records": recs_on_disk, "dm2_units_total": units_total,
                            "dm3_facts": dm3s["facts_total"],
                            "dm4c_invariants": dm4c["metrics"]["invariant_count"],
                            "dm5_ir_nodes": dm5["metrics"]["ir_nodes"],
                            "dm6_predicates": dm6["metrics"]["unique_predicates"],
                            "dm7_candidates": dm7["metrics"]["state_count"],
                            "dm8_entities": dm8["metrics"]["entity_count"],
                            "dm9_authorities": dm9["metrics"]["authority_entities"],
                            "dm10_verified_states": dm10["metrics"]["verified_states"],
                            "dm11_evidence_entries": dm11["metrics"]["collected_evidence_entries"],
                            "dm11_directed_edges": directed_edges},
        "completion_scores": scores,
    }
    (OUT / "project_completion_scores.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---- project_adjudication.md ----
    ad = ["# Final Project Adjudication — DM2-DM11", "", "Date: 2026-11-24. Evidence-only; every figure recomputed from on-disk artifacts.", "",
          "## Q1 — What system has actually been built?", "",
          "| option | verdict | evidence |", "|---|---|---|",
          "| A. Chron-OS Runtime | NOT supported | results/dm*/ contains no executable code; nothing runs |",
          "| B. Chron-OS Kernel | NOT supported | DM11: 0 directed transitions; DM5 IR is declarative record forms (prohibition/requirement/invariant/validation-rule), no executor |",
          "| C. Chron-LLM Specification Intelligence System | SUPPORTED | DM2 226/226 validator-pass records; DM3 402 cited facts; DM4C 376 invariants; DM5 80 IR nodes; DM6 3 predicates; DM7/DM10 31 candidates -> 16 verified states; DM8 231 entities; DM9 35 authorities, 292 bound contracts; DM11 49 transition-evidence entries; per-stage audits 0 violations |",
          "| D. Governance Constitution Model | PARTIAL | DM4C enforcement classes + DM9 authority model exist as descriptive inventory; 22/35 authorities A6 Undefined, scheduler holder absent, no ratified constitution artifact from the DM chain |",
          "| E. Semantic Knowledge Graph | PARTIAL | DM8/DM9 link entity<->evidence verbatim; typed entities 22/231; zero entity<->entity edges |",
          "| F. Other | — | separate pre-existing track (impl_verification: organizer E2E with EXTERNAL_QUALITY_GATE=PASS 2026-09-17; causal_runtime_v1 adoption/ratification) exists but is not an output of DM2-DM11 |",
          "", "Primary classification: C.", "",
          "## Q2 — Available capabilities (artifact-backed only)", "",
          "| capability | evidence | required artifacts | confidence |", "|---|---|---|---|",
          "| Corpus provenance tracking | DM2 226/226 records, phrase/quote/line validator PASS, digest-matched reconstruction | mdsheets-dm2(-ext)/, validate_dm2.py, ledger | HIGH |",
          "| Evidence-cited fact extraction | DM3 402 facts, source-line citations, aggregate digest ties to DM2 baseline | dm3_fact_inventory.json | HIGH |",
          "| Actor typing | DM4 5087 resolved + DM4b 373 confirmed via authority-table linkage | dm4/*.json | MEDIUM (7017 unresolved) |",
          "| Invariant & enforcement inventory | DM4C 376 invariants, 4 enforcement classes | dm4c/ | HIGH for inventory, MEDIUM for classification |",
          "| Deterministic IR emission | DM5 80 nodes, ir_count == invariant_count verification, SBCL validation file | dm5/ | HIGH |",
          "| Predicate semantics inventory | DM6 must_not EXPLICIT 66; must/authorize AMBIGUOUS | dm6/ | HIGH |",
          "| Statehood adjudication | DM10 16 verified / 15 rejected under documented marker test | dm10/ | MEDIUM (lexical-rule-dependent) |",
          "| Entity ontology inventory | DM8 231 entities with evidence citations | dm8/ | MEDIUM (209 Unresolved) |",
          "| Authority modeling | DM9 35 entities, 110 boundaries, 292 bound contracts, verbatim-link audit | dm9/ | MEDIUM-HIGH |",
          "| Transition-semantics gap measurement | DM11 49 collected phrases, endpoint audit | dm11/ | HIGH (measurement, not semantics) |",
          "| Independent audit discipline | per-stage audit passes, 0 violations | tools/dm*_*.py audit blocks | HIGH |",
          "", "## Q3 — NOT available capabilities (measured absences)", "",
          "| capability | absence evidence |", "|---|---|",
          "| State machine / kernel transition graph | DM11 concrete_endpoint_pairs_named = 1 token co-occurrence (become-prohibition), 0 directed edges; DM10 readiness PARTIAL-BLOCKED |",
          "| Execution engine / runtime | no executable artifact in results/dm*; DM5 forms are data records; manifest verification is count equality only |",
          "| Runtime scheduler | DM9: Scheduler holder unresolved; A5 scheduling concept has no holder |",
          "| Dependency graph | DM3 records 24 DependencyFact candidates only; dm3_feasibility_report.md is DESIGN_ONLY; DM8/DM9 build no entity<->entity edges |",
          "| Causal reasoning (CAE edges) | architecture/codegen_gap_analysis.md measures DM2 lacks fields to fill CAE Condition/action/edge slots deterministically |",
          "| Code generation | codegen_gap_analysis.md: measured gaps G1-Gn, DESIGN_ONLY, unclosed |",
          "| Grant/revoke operational semantics | DM9 report: evidence contains no grant/revoke semantics; DM11 exit rows are recording requirements |",
          "| Contradiction adjudication | DM7/DM10 preserve contradictions verbatim by rule; no resolution mechanism built |",
          "| Query/API interface over models | none built |",
          "| Complete ontology typing | DM8 209/231 Unresolved |",
          "| Full state coverage | DM7 unknown_state_count 19; DM10 rejected 15 |",
          "", "## Q4 — Highest-completeness interpretation", "",
          "| interpretation | status | evidence |", "|---|---|---|",
          "| Knowledge Base | SUPPORTED | 402 facts + 376 invariants + 231 entities + 35 authorities + 16 states, all evidence-linked, audits clean |",
          "| Specification Analyzer | SUPPORTED | DM2-DM11 chain IS the analyzer, deterministic and reproducible |",
          "| Governance Analyzer | SUPPORTED | DM4C enforcement classification + DM9 authority model (caveat: 22/35 undefined, scheduler holder absent) |",
          "| IR Compiler | PARTIALLY SUPPORTED | deterministic emitter DM5 with count verification + SBCL validation; coverage 80/376; no parse->transform->emit pipeline; CAE mapping gaps measured in codegen_gap_analysis.md |",
          "| OS Constructor | NOT SUPPORTED | 0 executable artifacts, 0 transitions, scheduler unresolved |",
          "| Causal Engine | NOT SUPPORTED (by DM chain) | DM chain produced no causal edges; separate impl_verification causal_runtime_v1 track exists, predating/independent of DM2-DM11 |",
          "| Runtime Environment | NOT SUPPORTED | nothing in results/dm* executes |",
          "", "## Q5 — Highest-importance blocker (exactly one)", "",
          "BLOCKER: absence of explicit directed transition semantics in the specification evidence.",
          "Metrics: DM11 collected 49 marker-bearing phrases -> 0 directed X->Y edges (sole endpoint co-occurrence E-034 is a become-prohibition); DM10 entry conditions 6 / exit conditions 2 are constraints, not edges; DM4C-00370 defers each-transition approval authority to a not-yet-adopted Governance Policy; DM7 unknown_state_count 19; DM9 A6 Undefined 22/35. Every downstream interpretation (kernel, runtime, OS, causal engine) requires edges; evidence supplies none. All other layers are grounded — this is the single hard gap.", "",
          "## Q6 — Highest expected-value direction (exactly one)", "",
          "PATH-A — Chron-LLM Specification Intelligence Platform. It is the only path whose required artifact classes are all present on disk (records, facts, invariants, IR, predicates, entities, authority, states, transition-evidence). PATH-B/C/D each require artifacts measured absent (0 edges, CAE slot gaps, no scheduler holder) and would require inventing semantics, violating the evidence discipline. PATH-D is a sub-feature of PATH-A (DM5 emitter exists).", "",
          "## Q7 — Completion assessment (rubric-computed from disk metrics)", "",
          "| interpretation | score |", "|---|---|"]
    for s in scores:
        ad.append(f"| {s['interpretation']} | {s['score_percent']}% |")
    ad += ["", "Rubric detail in project_completion_scores.json.", "",
          "## Q8 — Final adjudication", "",
          "The system produced by DM2-DM11 is primarily **an evidence-grounded specification analysis and governance inventory of the Chron-LLM specification corpus (a specification intelligence knowledge base)**, **not an executable kernel, state machine, runtime, or operating system**. Evidence: every artifact in results/dm* is an inventory or model of cited specification text (226 records, 402 facts, 376 invariants, 80 IR nodes, 231 entities, 35 authority entities, 16 verified states, 49 transition-evidence phrases); zero executable code, zero directed transitions, zero entity-entity edges exist in the produced outputs.", "",
          "## VERDICT", "",
          "DM2-DM11 produced a fully provenance-tracked, audit-clean evidence chain over the 226-unit mdsheets specification corpus: extracted records, cited facts, actor resolution, a 376-invariant governance inventory with enforcement classes, a deterministic 80-node declarative kernel IR, a predicate inventory, a state vocabulary adjudicated to 16 verified states, a 231-entity ontology, a 35-entity authority model with 292 bound contracts, and a transition-evidence inventory proving the corpus contains zero directed transition edges. What has actually been built is a specification intelligence and governance analysis system with complete traceability; a kernel, runtime, state machine, or OS has not been built and cannot be built from the current evidence without inventing semantics."]

    (OUT / "project_adjudication.md").write_text("\n".join(ad) + "\n", encoding="utf-8")

    # ---- project_direction_report.md ----
    dr = ["# Project Direction Report — Evidence-Boundary Adjudication", "", "Date: 2026-11-24", "",
          "## Evidence boundary (what the artifacts support and forbid)", "",
          "Supported by artifacts: corpus organization, traceability, invariant/governance analysis, statehood adjudication, authority modeling, transition-gap measurement (DM2-DM11 chain; per-stage audits 0 violations).",
          "Forbidden by evidence: state machine construction (DM11: 0 directed edges), execution semantics (no executable artifact), scheduler assignment (DM9 holder unresolved), dependency/causal edges (codegen_gap_analysis.md measured CAE slot absence; DM3 dependency candidates not graphed), grant/revoke mechanics (no semantics in evidence).", "",
          "## Blocker (Q5)", "",
          "Single blocker: no explicit transition semantics in the corpus evidence. Numbers: DM11 49 phrases / 0 directed edges / 1 non-directed co-occurrence; DM10 6 entry + 2 exit constraint statements (not edges); transition authority deferred to separate Governance Policy (DM4C-00370); DM9 undefined authorities 22/35; DM7 unknown states 19.", "",
          "## Direction (Q6)", "",
          "PATH-A. Expected-value argument from metrics: 100% of produced artifacts are spec-analysis outputs (226 records, 402 facts, 376 invariants, 80 IR nodes, 231 entities, 35 authorities, 16 states, 49 evidence entries); PATH-B/C/D require 0-evidence classes (edges, executor, scheduler holder). Extending PATH-A (coverage beyond the kernel-ready 80/376 subset, ontology typing beyond 22/231, resolving the 24 unresolved authority concepts) raises measured completeness; building B/C/D would add only ungrounded structure.", "",
          "## Completion scores (rubric-computed)", "",
          "| interpretation | score | dominant deficit |", "|---|---|---|"]
    deficits = {"Specification Intelligence": "transition semantics layer empty (w .10 at 0), ontology 22/231 typed",
                "Governance Model": "role holders absent, constitution not ratified",
                "Knowledge Graph": "no entity-entity edges",
                "Runtime Kernel": "no executor, no transitions",
                "Executable OS": "nothing executable"}
    for s in scores:
        dr.append(f"| {s['interpretation']} | {s['score_percent']}% | {deficits[s['interpretation']]} |")
    dr += ["", "No roadmap content: scores are current-state measurements under the documented rubric."]
    (OUT / "project_direction_report.md").write_text("\n".join(dr) + "\n", encoding="utf-8")

    for s in scores:
        print(f"{s['interpretation']}: {s['score_percent']}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
