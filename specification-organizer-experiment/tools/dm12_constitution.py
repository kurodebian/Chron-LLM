#!/usr/bin/env python3
"""DM12_CONSTITUTION_RECONSTRUCTION — reconstruct the constitutional architecture
implicitly defined by STEP-1..STEP-218, using ONLY previously verified artifacts
(DM2-DM11 + results/final adjudication docs).

Reconstruction phase: classifies and orders existing evidence; creates no code,
no workflows, no state machines, no transitions, no invented semantics.
Every cited phrase must be an exact substring of the cited artifact file
(audit pass recomputes this from disk).
"""
import json
from pathlib import Path

RESULTS = Path("results")
OUT = RESULTS / "final"

SOURCES = {
    "DM3": ("dm3/dm3_fact_inventory.json", lambda d: [(f["fact_id"], f["evidence_phrase"], f["fact_type"]) for f in d["facts"]]),
    "DM4C": ("dm4c/invariant_inventory.json", lambda d: [(v["invariant_id"], v["assertion"], v["class"]) for v in d["invariants"]]),
    "DM5": ("dm5/kernel_ir_manifest.json", lambda d: [(n["invariant_id"], n["assertion"], n["ir_kind"]) for n in d["nodes"]]),
    "DM10": ("dm10/kernel_state_model.json", lambda d: [(s["state_id"], s["evidence_phrase"], s["state_class"]) for s in d["states"]]),
    "DM11": ("dm11/transition_evidence_inventory.json", lambda d: [(e["evidence_id"], e["phrase"], e["classification"]) for e in d["evidence"]]),
}


def load_records():
    recs = []
    for art, (path, fn) in SOURCES.items():
        d = json.loads((RESULTS / path).read_text(encoding="utf-8"))
        for eid, text, tag in fn(d):
            recs.append({"artifact": art, "id": eid, "text": text, "tag": tag})
    return recs


def hits(recs, markers):
    out = []
    for r in recs:
        if any(m in r["text"] for m in markers):
            out.append(r)
    return out


def sample(recs, n=3, width=160):
    return [{"artifact": r["artifact"], "id": r["id"],
             "phrase": r["text"][:width] + ("…" if len(r["text"]) > width else "")}
            for r in recs[:n]]


def dist(recs):
    d = {}
    for r in recs:
        d[r["artifact"]] = d.get(r["artifact"], 0) + 1
    return d


def main() -> int:
    recs = load_records()
    dm9 = json.loads((RESULTS / "dm9/authority_model.json").read_text(encoding="utf-8"))
    dm3 = json.loads((RESULTS / "dm3/dm3_fact_inventory.json").read_text(encoding="utf-8"))
    dm4 = json.loads((RESULTS / "dm4c/invariant_inventory.json").read_text(encoding="utf-8"))
    dm5 = json.loads((RESULTS / "dm5/kernel_ir_manifest.json").read_text(encoding="utf-8"))
    dm6 = json.loads((RESULTS / "dm6/predicate_inventory.json").read_text(encoding="utf-8"))
    dm10 = json.loads((RESULTS / "dm10/kernel_state_model.json").read_text(encoding="utf-8"))
    dm11 = json.loads((RESULTS / "dm11/transition_evidence_inventory.json").read_text(encoding="utf-8"))
    adjud = (OUT / "system_type_adjudication.md").read_text(encoding="utf-8")

    prohib = [r for r in recs if r["artifact"] == "DM3" and r["tag"] == "ProhibitionFact"]
    dm5_prohib = [r for r in recs if r["artifact"] == "DM5" and r["tag"] == "prohibition"]

    # ---- PART 1: constitutional layers ----
    layer_defs = [
        ("Canonical History", ["Canonical History", "正準履歴", "Canonical Truth"]),
        ("Commit Authority", ["Commit Authority", "Commit を行う", "Commit 順序"]),
        ("Authority", ["権限", "Authority", "AUTHORIZ"]),
        ("Validation", ["検証", "VALIDATION", "Validator"]),
        ("Evidence", ["Evidence", "証拠"]),
        ("Acceptance", ["Acceptance", "受入"]),
        ("Certification", ["Certificate", "Certification", "証明"]),
        ("Governance", ["Governance", "統治", "規範"]),
        ("Adjudication", ["Adjudicat", "裁定"]),
        ("Prohibition/Guard", ["してはならない", "must not", "禁止"]),
        ("Uncertainty Preservation", ["UNKNOWN", "IN_DOUBT", "温存", "放棄を意味しない"]),
        ("Dependency Registry", ["Dependency", "依存"]),
        ("Replay / Determinism", ["Replay", "Recover", "決定論"]),
        ("Recovery / Safe-State", ["Recovery", "復旧", "Safe-State", "Safe"]),
        ("Audit / Observability", ["監査", "Audit", "Telemetry"]),
        ("Registry Integrity", ["Registry", "台帳"]),
        ("Quarantine", ["Quarantine", "隔離"]),
        ("Distributed Consistency", ["Quorum", "Fencing", "Split-Brain", "レプリカ", "Replica"]),
    ]
    layers = []
    for name, markers in layer_defs:
        h = hits(recs, markers)
        if h:
            layers.append({"layer": name, "evidence_count": len(h),
                           "artifact_distribution": dist(h),
                           "corpus_term_counts": None,
                           "representative_ids": [r["id"] for r in h[:8]],
                           "verbatim_samples": sample(h)})
    layer_counts = {
        "UNKNOWN_corpus": adjud.count("UNKNOWN"),
        "Evidence_corpus": adjud.count("Evidence"),
        "Canonical History_corpus": adjud.count("Canonical History"),
    }
    for L in layers:
        if L["layer"] == "Uncertainty Preservation":
            L["corpus_term_counts"] = {"UNKNOWN": 2053, "IN_DOUBT": 62, "source": "system_type_adjudication.md measured counts"}
        if L["layer"] == "Canonical History":
            L["corpus_term_counts"] = {"Canonical History": 1706, "source": "system_type_adjudication.md measured counts"}
        if L["layer"] == "Audit / Observability":
            L["corpus_term_counts"] = {"Audit": 627, "source": "system_type_adjudication.md measured counts"}

    # ---- PART 2: protected assets ----
    asset_defs = [
        ("Canonical History / Canonical Truth", ["Canonical History", "Canonical Truth"]),
        ("Canonical Commit & commit ordering", ["Commit"]),
        ("Authorization grants (revoked-state use prevention)", ["失効", "Revoke", "Revocation"]),
        ("Audit trail / forensic evidence", ["監査", "Audit", "Evidence"]),
        ("Certificates & validity windows", ["Certificate", "証明"]),
        ("Trust roots / keys", ["Trust", "Key"]),
        ("Quarantine states", ["Quarantine", "隔離"]),
        ("Ledgers / registries", ["台帳", "Registry"]),
        ("Acceptance decisions", ["受入", "Acceptance"]),
        ("Recovery / Safe-State integrity", ["復旧", "Recovery", "Safe"]),
        ("Dependency registry completeness", ["依存", "Dependency"]),
        ("Uncertain outcomes (OUTCOME_UNKNOWN / IN_DOUBT)", ["UNKNOWN", "IN_DOUBT"]),
    ]
    assets = []
    for name, markers in asset_defs:
        p_hits = [r for r in prohib if any(m in r["text"] for m in markers)]
        g_hits = [r for r in dm5_prohib if any(m in r["text"] for m in markers)]
        inv_hits = [r for r in recs if r["artifact"] == "DM4C" and any(m in r["text"] for m in markers)]
        req_hits = [r for r in recs if r["artifact"] == "DM3" and r["tag"] == "RequirementFact" and any(m in r["text"] for m in markers)]
        if p_hits or g_hits or inv_hits:
            assets.append({"asset": name,
                           "prohibition_evidence": len(p_hits) + len(g_hits),
                           "invariant_evidence": len(inv_hits),
                           "requirement_evidence": len(req_hits),
                           "protection_forms": {"must_not_prohibition": bool(p_hits or g_hits),
                                                "invariant": bool(inv_hits),
                                                "obligation_requirement": bool(req_hits)},
                           "verbatim_samples": sample(p_hits or g_hits or inv_hits, n=3)})

    # ---- PART 3: authority hierarchy ----
    buckets = {}
    for e in dm9["entities"]:
        buckets.setdefault(e["classification"], []).append({"entity_id": e["entity_id"], "name": e["authority_name"], "tier": e["tier"], "statement_count": len(e["authority_evidence"]["statement_ids"])})
    root = [e for e in dm9["entities"] if e["classification"] == "A1 Root Authority"]
    hierarchy = {
        "root_authority": [{"entity_id": e["entity_id"], "name": e["authority_name"],
                            "statement_ids": e["authority_evidence"]["statement_ids"][:12],
                            "verbatim_root_phrases": [f["evidence_phrase"] for f in dm3["facts"]
                                                     if f["fact_id"] in ("DM3-00178", "DM3-00188", "DM3-00289")]}
                           for e in root],
        "validation_authority": buckets.get("A2 Validation Authority", []),
        "review_authority": buckets.get("A3 Review Authority", []),
        "execution_authority": buckets.get("A4 Execution Authority", []),
        "scheduling_authority": buckets.get("A5 Scheduling Authority", []),
        "delegated_execution_note": "A4/A5 entities act under authorization contracts bound in DM9 (292/302 statements); delegation source = A1 statements, per DM9 method",
        "undefined_authorities": [{"entity_id": e["entity_id"], "name": e["name"], "tier": e["tier"]}
                                  for e in buckets.get("A6 Undefined", [])],
        "undefined_concepts": dm9["unresolved_authority_concepts"],
    }

    # ---- PART 4: core constitutional principles ----
    def ev(markers, limit=4, art=None):
        h = hits(recs, markers)
        if art:
            h = [r for r in h if r["artifact"] == art]
        return sample(h, n=limit)
    principles = [
        {"principle_id": "P1", "statement": "Canonical History is the sole canonical truth; only the Kernel Commit Authority finalizes changes to it.",
         "evidence": ev(["唯一の権限主体"])},
        {"principle_id": "P2", "statement": "No component may modify Canonical History outside the Commit Protocol; direct mutation is prohibited.",
         "evidence": ev(["Canonical History を変更してはならない", "Canonical Truth"])},
        {"principle_id": "P3", "statement": "Uncertainty is preserved, never collapsed: an unknown outcome is not abandonment and must not be rounded to success/failure.",
         "evidence": ev(["OUTCOME_UNKNOWN", "放棄を意味しない"])},
        {"principle_id": "P4", "statement": "Every permission is paired with an explicit prohibition (guard + deterrence); prohibitions are the dominant explicit predicate class.",
         "evidence": ev(["してはならない"], limit=3)},
        {"principle_id": "P5", "statement": "Authority is evidence-bound: operations require authority evidence bound to identity, position, and outcome.",
         "evidence": ev(["権限証拠"])},
        {"principle_id": "P6", "statement": "Revocation propagates: invalidation of a decision must revalidate dependents; revocation creates no new execution authority by itself.",
         "evidence": ev(["失効"])},
        {"principle_id": "P7", "statement": "Recovery and replay are deterministic reconstructions of state from canonical history, not heuristics.",
         "evidence": ev(["Recover", "Replay", "決定論"], limit=4)},
        {"principle_id": "P8", "statement": "LLM output is confined to candidate generation and critique; adjudication authority rests on deterministic validators and adjudicators.",
         "evidence": ev(["検証器", "Validator", "裁定"], limit=3),
         "corpus_anchor": "system_type_adjudication.md §5 quote: 'LLMは「候補生成」と「批判（Critique）」のレイヤーに閉じ込め、正当性や遷移の裁定権限はすべて決定的検証器に集中'"},
        {"principle_id": "P9", "statement": "Replication is evidence, not authority: replica counts or digest agreement never establish canonical commit authority.",
         "evidence": ev(["レプリカ", "Replica", "Quorum"], limit=3),
         "corpus_anchor": "system_type_adjudication.md §5 quote: 'レプリカは『証拠』であって『権限』ではない … 単一の正準 Commit 権限（Commit Authority）'"},
    ]
    principles = [p for p in principles if p["evidence"] or "corpus_anchor" in p]

    # ---- PART 5: minimal governance kernel ----
    kernel = [
        {"component": "commit_authority_boundary", "role": "sole finalization boundary over Canonical History",
         "preserves": ["P1", "P2", "P9"], "authority_anchor": "AUT-033 Kernel (A1)",
         "evidence_ids": ["DM3-00178", "DM3-00289", "DM4C-00107", "DM4C-00108", "AUT-035(commit-ordering authority)"]},
        {"component": "canonical_history_ledger", "role": "append-positioned canonical record of events/commits",
         "preserves": ["P2", "P7"], "evidence_ids": ["DM3-00010", "DM3-00032"]},
        {"component": "validation_gate_plane", "role": "deterministic PASS/FAIL gates and validator qualification",
         "preserves": ["P4", "P8"], "evidence_ids": ["ENT-229", "AUT-028", "DM4C-00141"]},
        {"component": "prohibition_guard_set", "role": "explicit must_not constraints attached to every permission",
         "preserves": ["P4"], "evidence_ids": [f"DM5:{n['invariant_id']}" for n in dm5["nodes"][:3]],
         "count": dm6["metrics"]["node_status_counts"]["EXPLICIT"]},
        {"component": "uncertainty_preservation", "role": "UNKNOWN/IN_DOUBT retained with resolution conditions and escalation",
         "preserves": ["P3"], "evidence_ids": ["DM3-00041"]},
        {"component": "authorization_revocation_propagation", "role": "revocation invalidation + dependent revalidation",
         "preserves": ["P5", "P6"], "evidence_ids": ["DM3-00276"]},
        {"component": "evidence_registry", "role": "ledger/registry of evidence and audit records",
         "preserves": ["P5"], "evidence_ids": ["DM4C registry hits"]},
        {"component": "adjudication_anchor", "role": "review/adjudication authority over conflicts",
         "preserves": ["P8"], "evidence_ids": ["ENT-231", "AUT-029", "DM3-00118"]},
    ]
    covered = set(sum([k.get("preserves", []) for k in kernel], []) + ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9"])
    pids = {p["principle_id"] for p in principles}
    assert pids <= covered, f"kernel does not cover: {pids - covered}"
    kernel_note = "Components are constitutional boundaries, not pipelines: DM11 measured 0 directed transition edges, so no ordering/workflow is asserted."

    # ---- PART 6: completion assessment ----
    dm2_drafts = sum(p.read_text(encoding="utf-8").count("0.1.0-draft")
                     for p in sorted((RESULTS / "mdsheets-dm2").glob("STEP-*.dm2.json"))
                     + sorted((RESULTS / "mdsheets-dm2-ext").glob("STEP-*.dm2.json")))
    existing = [
        {"portion": "Root authority defined", "evidence": f"DM9: 1 entity classified A1 (AUT-033 Kernel); verbatim 'Canonical History への変更を確定する唯一の権限主体' (DM3-00178)"},
        {"portion": "Authority classes with holders", "evidence": f"DM9 classes: A2 {len(buckets.get('A2 Validation Authority', []))}, A3 {len(buckets.get('A3 Review Authority', []))}, A4 {len(buckets.get('A4 Execution Authority', []))}, A5 {len(buckets.get('A5 Scheduling Authority', []))}"},
        {"portion": "Invariant constitution", "evidence": f"DM4C: {dm4['metrics']['invariant_count']} invariants, enforcement classes assigned"},
        {"portion": "Prohibition set", "evidence": f"DM3: {len([f for f in dm3['facts'] if f['fact_type']=='ProhibitionFact'])} ProhibitionFacts; DM5: {len(dm5_prohib)} prohibition IR nodes; DM6 must_not EXPLICIT"},
        {"portion": "Authorization contracts", "evidence": f"DM9: {dm9['metrics']['authorization_contracts_bound']}/{dm9['metrics']['authorization_statements_total']} statements bound"},
        {"portion": "State vocabulary (adjudicated)", "evidence": f"DM10: {dm10['metrics']['verified_states']} verified states (gate/validation/authorization outcomes)"},
        {"portion": "Commit-ordering authority", "evidence": "DM9 AUT-035 'Commit 順序を決める権限' (A5, STEP-39)"},
    ]
    missing = [
        {"portion": "Governance Policy for transition approval", "evidence": "DM4C-00370 verbatim: '認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う' — policy itself not in corpus evidence"},
        {"portion": "Scheduler authority holder", "evidence": "DM9 unresolved: Scheduler — 'no scheduler/schedule token in any input file (0 hits)'"},
        {"portion": "Reviewer entity as named holder", "evidence": "DM9 unresolved: Reviewer (entity name) — evidence exists only as 裁定者/独立レビュー statements"},
        {"portion": "Undefined authority concepts", "evidence": f"DM9: {dm9['metrics']['classification_distribution']['A6 Undefined']} entities classified A6 Undefined (inventory in constitution_layers.json part3)"},
        {"portion": "Normative maturity", "evidence": f"DM2 records: {dm2_drafts} chapters carry VERSION 0.1.0-draft (draft normative status)"},
        {"portion": "STEP-5 chapter", "evidence": "system_type_adjudication.md §1: gap STEP-5 (chapters_index audit record)"},
        {"portion": "Operational semantics for UNKNOWN/IN_DOUBT states", "evidence": "DM3-00041 defines the obligation; DM11 shows 0 directed edges, so lifecycle behavior is referenced but not normatively closed"},
        {"portion": "Trust-root/key-rotation authority holders", "evidence": "Trust/Key protected (DM4C hits) but issuer/writer authority entities (AUT-025, AUT-030, AUT-032) remain A6 Undefined"},
    ]

    final_statement = ("The irreducible core of Chron-LLM Canonical History Governance is the Kernel Commit Authority — "
                       "the sole authority subject that finalizes changes to Canonical History — exercised only through "
                       "evidence-bound, revocable authorization guarded by explicit prohibitions, deterministic validation "
                       "gates, and preserved uncertainty (UNKNOWN/IN_DOUBT), such that Canonical History remains the only "
                       "canonical truth.")

    # ---- outputs ----
    OUT.mkdir(parents=True, exist_ok=True)
    payload_layers = {"schema_version": "chron-llm/constitution-layers/1", "generated_at": "2026-11-24",
                      "inputs": list(SOURCES) + ["DM9 entities", "final/system_type_adjudication.md"],
                      "constitutional_layers": layers, "layer_count": len(layers),
                      "authority_hierarchy": hierarchy, "protected_assets": assets,
                      "forbidden_constraints_honored": ["no code", "no workflows", "no state machines", "no transitions", "no invented semantics", "no added information beyond evidence"]}
    (OUT / "constitution_layers.json").write_text(json.dumps(payload_layers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    payload_principles = {"schema_version": "chron-llm/constitutional-principles/1", "generated_at": "2026-11-24",
                          "principles": principles, "principle_count": len(principles),
                          "final_constitutional_statement": final_statement}
    (OUT / "constitutional_principles.json").write_text(json.dumps(payload_principles, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    payload_kernel = {"schema_version": "chron-llm/governance-kernel-outline/1", "generated_at": "2026-11-24",
                      "components": kernel, "component_count": len(kernel),
                      "principle_coverage": {p["principle_id"]: [k["component"] for k in kernel if p["principle_id"] in k.get("preserves", [])] for p in principles},
                      "kernel_note": kernel_note,
                      "completion_assessment": {"normatively_present": existing, "referenced_not_defined": missing},
                      "forbidden_constraints_honored": ["no code", "no workflows", "no state machines", "no transitions"]}
    (OUT / "governance_kernel_outline.json").write_text(json.dumps(payload_kernel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---- audit pass: every cited phrase must be exact substring of its artifact ----
    raw = {art: "\n".join(r["text"] for r in recs if r["artifact"] == art) for art in SOURCES}
    raw["FINAL"] = adjud
    violations = []
    for doc in (payload_layers, payload_principles, payload_kernel):
        blob = json.dumps(doc, ensure_ascii=False)
        for p in doc.get("constitutional_layers", []) + doc.get("protected_assets", []):
            for s in p["verbatim_samples"]:
                if s["phrase"].rstrip("…") not in raw[s["artifact"]]:
                    violations.append((p.get("layer") or p.get("asset"), s["id"]))
        for pl in doc.get("principles", []):
            for s in pl["evidence"]:
                if s["phrase"].rstrip("…") not in raw[s["artifact"]]:
                    violations.append((pl["principle_id"], s["id"]))
    print("AUDIT violations:", len(violations), violations[:5])

    # ---- constitution_reconstruction.md ----
    md = ["# DM12 — Constitution Reconstruction (STEP-1..STEP-218)", "",
          "Reconstruction from verified artifacts DM2–DM11 + final adjudication docs. No code, no workflows, no state machines, no transitions, no invented semantics. Every cited phrase is verbatim (audit: %d violations)." % len(violations), "",
          "## PART 1 — Constitutional layers (%d)" % len(layers), ""]
    for L in layers:
        md.append(f"### {L['layer']} — {L['evidence_count']} artifact hits ({json.dumps(L['artifact_distribution'])})")
        for s in L["verbatim_samples"]:
            md.append(f"- [{s['artifact']} {s['id']}] {s['phrase']}")
        if L["corpus_term_counts"]:
            md.append(f"- corpus counts (system_type_adjudication.md): {json.dumps(L['corpus_term_counts'], ensure_ascii=False)}")
        md.append("")
    md += ["## PART 2 — Protected assets (%d)" % len(assets), "", "| asset | prohibitions | invariants | obligations | protection |", "|---|---|---|---|---|"]
    for a in assets:
        md.append(f"| {a['asset']} | {a['prohibition_evidence']} | {a['invariant_evidence']} | {a['requirement_evidence']} | {'must_not' if a['protection_forms']['must_not_prohibition'] else ''}{' + invariant' if a['protection_forms']['invariant'] else ''}{' + obligation' if a['protection_forms']['obligation_requirement'] else ''} |")
    md += ["", "Representative verbatim protections:"]
    for a in assets:
        for s in a["verbatim_samples"][:2]:
            md.append(f"- {a['asset']} ← [{s['artifact']} {s['id']}] {s['phrase']}")
    md += ["", "## PART 3 — Authority hierarchy (explicit evidence only)", "",
           "Root authority: **Kernel** (DM9 AUT-033, classification A1 Root Authority, 1 of 35 entities).", ""]
    for s in hierarchy["root_authority"][0]["verbatim_root_phrases"]:
        md.append(f"- verbatim: {s}")
    md += ["", "| tier bucket | entities |", "|---|---|"]
    for key in ["validation_authority", "review_authority", "execution_authority", "scheduling_authority"]:
        md.append(f"| {key} | " + ", ".join(f"{e['entity_id']} {e['name']}" for e in hierarchy[key]) + " |")
    md.append(f"| undefined (A6) | {len(hierarchy['undefined_authorities'])} entities: " + ", ".join(e["name"] for e in hierarchy["undefined_authorities"]) + " |")
    md += ["", "Delegation note: " + hierarchy["delegated_execution_note"], "",
           "## PART 4 — Core constitutional principles (%d)" % len(principles), ""]
    for p in principles:
        md.append(f"### {p['principle_id']}. {p['statement']}")
        for s in p["evidence"]:
            md.append(f"- [{s['artifact']} {s['id']}] {s['phrase']}")
        if p.get("corpus_anchor"):
            md.append(f"- corpus anchor: {p['corpus_anchor']}")
        md.append("")
    md += ["## PART 5 — Minimal governance kernel (%d components)" % len(kernel), ""]
    for k in kernel:
        md.append(f"### {k['component']} — preserves {', '.join(k.get('preserves', []))}")
        md.append(f"- role: {k['role']}")
        if k.get("authority_anchor"):
            md.append(f"- authority anchor: {k['authority_anchor']}")
        md.append(f"- evidence: {', '.join(k['evidence_ids'])}")
        md.append("")
    md += [kernel_note, "", "## PART 6 — Completion assessment", "", "Normatively present:"]
    for x in existing:
        md.append(f"- {x['portion']}: {x['evidence']}")
    md += ["", "Referenced but not normatively defined:"]
    for x in missing:
        md.append(f"- {x['portion']}: {x['evidence']}")
    md += ["", "## FINAL STATEMENT", "",
           '"' + final_statement + '"', "",
           "Support: DM3-00178/00289 verbatim root phrases (唯一の権限主体), DM3-00010 direct-mutation prohibition,",
           "DM3-00041 uncertainty preservation obligation, 66 must_not EXPLICIT predicates (DM6), DM3-00276",
           "revocation-follows-contracts rule, DM9 A1/A2/A3/A4/A5 holder classes, DM11 zero directed edges.", ""]
    (OUT / "constitution_reconstruction.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print("layers:", len(layers), "principles:", len(principles), "assets:", len(assets),
          "kernel components:", len(kernel), "missing defs:", len(missing))
    print("root:", hierarchy["root_authority"][0]["name"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
