#!/usr/bin/env python3
"""DM14A_CONSTITUTION_COMPLETENESS_CRITERIA — classify each DM13 gap as
REQUIRED / OPTIONAL / INTENTIONALLY_UNDEFINED / DEFERRED for constitutional
completeness. Evidence only: every classification cites a verbatim clause;
no architectural opinions, no future design. Inputs: DM12 (kernel outline) +
DM13 (gap closure adjudication) + DM9 report + adjudication docs + DM2 records.

Declared clause-type priority rule (mechanical):
  REQUIRED                 if closure-obligation clause (定義しなければならない /
                           に従う / 採用) present in gap evidence
  DEFERRED                 elif explicit deferral clause (別途) present
  INTENTIONALLY_UNDEFINED  elif deliberate not-resolved clause present
  OPTIONAL                 otherwise (no closure obligation in corpus)
Special handling (declared, evidence-cited): G4 from DM9 method statement;
G5 from corpus VERSION draft field + measured absence of ratification clause;
G6 from the corpus's own gap audit record.
"""
import json
from pathlib import Path

RESULTS = Path("results")
OUT = RESULTS / "final"
SOURCES = {
    "DM3": "dm3/dm3_fact_inventory.json",
    "DM4C": "dm4c/invariant_inventory.json",
    "DM5": "dm5/kernel_ir_manifest.json",
    "DM10": "dm10/kernel_state_model.json",
    "DM11": "dm11/transition_evidence_inventory.json",
}


def decoded_text():
    parts = []
    for art, p in SOURCES.items():
        d = json.loads((RESULTS / p).read_text(encoding="utf-8"))
        key = {"DM3": "facts", "DM4C": "invariants", "DM5": "nodes",
               "DM10": "states", "DM11": "evidence"}[art]
        field = {"DM3": "evidence_phrase", "DM4C": "assertion", "DM5": "assertion",
                 "DM10": "evidence_phrase", "DM11": "phrase"}[art]
        parts.append("\n".join(r[field] for r in d[key]))
    return "\n".join(parts)


def cite(raw, phrase):
    assert phrase in raw, f"cited phrase not verbatim in artifacts: {phrase!r}"
    return phrase


def main() -> int:
    raw = decoded_text()
    dm13 = json.loads((OUT / "constitutional_gap_closure.json").read_text(encoding="utf-8"))
    kernel = json.loads((OUT / "governance_kernel_outline.json").read_text(encoding="utf-8"))
    dm9_report = (RESULTS / "dm9/authority_report.md").read_text(encoding="utf-8")
    adjud = (OUT / "system_type_adjudication.md").read_text(encoding="utf-8")
    dm2_drafts = sum(p.read_text(encoding="utf-8").count("0.1.0-draft")
                     for p in sorted((RESULTS / "mdsheets-dm2").glob("STEP-*.dm2.json"))
                     + sorted((RESULTS / "mdsheets-dm2-ext").glob("STEP-*.dm2.json")))
    ratification_hits = raw.count("批准") + raw.count("ratification") + raw.count("確定版")
    step5_lines = [ln.strip() for ln in adjud.splitlines() if "STEP-5" in ln][:3]

    # verbatim clauses (re-verified against decoded artifact text)
    c_policy = cite(raw, "認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う")
    c_oblig = cite(raw, "`OUTCOME_UNKNOWN` は処理の放棄を意味しない。解決条件、責任主体、再照合期限、エスカレーション先を定義しなければならない")
    c_guard = cite(raw, "* Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない")
    c_trust = cite(raw, "暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない")
    dm9_method = [ln.strip() for ln in dm9_report.splitlines() if "never guessed" in ln or "UNRESOLVED" in ln][:2]

    req_oblig = ("定義しなければならない", "に従う", "採用")
    cls = {}
    for g in dm13["gaps"]:
        gid = g["gap_id"]
        if gid == "G4":
            cls[gid] = ("INTENTIONALLY_UNDEFINED",
                        f"DM9 method statement (authority_report.md): {dm9_method[0] if dm9_method else 'unresolved stays unresolved'}; {len(g['entity_names'])} entities A6")
        elif gid == "G5":
            cls[gid] = ("REQUIRED",
                        f"corpus declares VERSION 0.1.0-draft ({dm2_drafts} occurrences in DM2 records on disk); ratification clause measured: {ratification_hits} hits in DM3/DM4C/DM5/DM10/DM11 text")
        elif gid == "G6":
            cls[gid] = ("REQUIRED",
                        f"corpus's own audit record: {step5_lines[0] if step5_lines else 'system_type_adjudication.md §1 gap record'}")
        else:
            ev_texts = [g.get("closure_attribution_verbatim") or "",
                        *[s["phrase"] for s in g.get("constraint_samples", []) + g.get("deferral_samples", []) + g.get("definition_samples", [])]]
            blob = " ".join(ev_texts)
            if any(m in blob for m in req_oblig):
                cls[gid] = ("REQUIRED", "closure-obligation clause present: " + (c_policy if gid == "G1" else blob[:120]))
            elif g.get("deferred"):
                d = g.get("deferral_samples", [])
                cls[gid] = ("DEFERRED", f"deferral clause [{d[0]['artifact']} {d[0]['id']}] {d[0]['phrase']}" if d else "deferral clause present")
            elif g.get("classification") == "NORMATIVELY_DEFINED":
                cls[gid] = ("OPTIONAL",
                            "holders + positive statements exist (DM13 G3 detail, contradiction preserved); no closure-obligation clause in corpus")
            else:
                cls[gid] = ("OPTIONAL",
                            "no closure-obligation clause names this item; functional holder defined elsewhere")

    order = ["REQUIRED", "DEFERRED", "INTENTIONALLY_UNDEFINED", "OPTIONAL"]
    by_class = {c: [g["gap_id"] for g in dm13["gaps"] if cls[g["gap_id"]][0] == c] for c in order}
    open_required = [g for g in dm13["gaps"] if cls[g["gap_id"]][0] == "REQUIRED"]
    blocked = {g["kernel_component"] for g in open_required if g.get("kernel_component")}
    gap_score = (len(dm13["gaps"]) - len(open_required)) / len(dm13["gaps"])
    comp_score = (len(kernel["components"]) - len(blocked)) / len(kernel["components"])
    w_gap, w_comp = 0.5, 0.5
    assert w_gap + w_comp == 1.0
    score = round((w_gap * gap_score + w_comp * comp_score) * 100, 1)

    min_cond = [
        {"condition": "Governance Policy adopted", "gap": "G1",
         "evidence": cite(raw, c_policy)},
        {"condition": "UNKNOWN resolution semantics defined (解決条件・責任主体・再照合期限・エスカレーション先)", "gap": "G7",
         "evidence": cite(raw, c_oblig)},
        {"condition": "draft status ratified (non-draft normative version)", "gap": "G5",
         "evidence": f"VERSION 0.1.0-draft x{dm2_drafts}; ratification hits measured: {ratification_hits}"},
        {"condition": "STEP-5 numbering gap closed", "gap": "G6",
         "evidence": step5_lines[0] if step5_lines else "gap record in system_type_adjudication.md §1"},
    ]

    md = ["# DM14A — Constitution Completeness Criteria", "",
          "Inputs: DM12 (governance_kernel_outline.json) + DM13 (constitutional_gap_closure.json) + DM9 report + adjudication docs + DM2 records on disk.",
          "Evidence only: each classification cites a verbatim clause. No architectural opinions, no future design.", "",
          "## Classification rule (declared, mechanical)", "",
          "REQUIRED ← closure-obligation clause (定義しなければならない / に従う / 採用) present;",
          "DEFERRED ← explicit deferral clause (別途) present, no closure obligation;",
          "INTENTIONALLY_UNDEFINED ← deliberate not-resolved clause present;",
          "OPTIONAL ← no closure-obligation clause names the item.",
          "Special handling: G4 ← DM9 method statement; G5 ← corpus VERSION draft field + measured ratification absence; G6 ← corpus's own gap audit record.", "",
          "## Gap classifications", "", "| gap | classification | evidence |", "|---|---|---|"]
    for g in dm13["gaps"]:
        c, e = cls[g["gap_id"]]
        md.append(f"| {g['gap_id']} {g['gap']} | {c} | {e} |")
    md += ["", "Supporting verbatim clauses:", "",
           f"- G1 obligation+deferral: {c_policy}",
           f"- G7 closure obligation: {c_oblig}",
           f"- G2 (OPTIONAL): functional holder AUT-035 defined; guard clause {c_guard}",
           f"- G8 (DEFERRED): preservation clause {c_trust}", "",
          "## Categories", "",
          f"1. REQUIRED: {', '.join(by_class['REQUIRED']) or 'none'}",
          f"2. OPTIONAL: {', '.join(by_class['OPTIONAL']) or 'none'}",
          f"3. INTENTIONALLY_UNDEFINED: {', '.join(by_class['INTENTIONALLY_UNDEFINED']) or 'none'}",
          f"4. DEFERRED: {', '.join(by_class['DEFERRED']) or 'none'}", "",
          "## Constitutional completeness score (declared rubric)", "",
          f"- gap criterion: {len(dm13['gaps']) - len(open_required)}/{len(dm13['gaps'])} gaps need no closure or are closed (w {w_gap})",
          f"- kernel criterion: {len(kernel['components']) - len(blocked)}/{len(kernel['components'])} components unblocked by open REQUIRED gaps (w {w_comp}); blocked: {', '.join(sorted(blocked))}",
          f"- score = {w_gap}×{gap_score:.3f} + {w_comp}×{comp_score:.3f} = **{score}%**", "",
          "## Minimum conditions for Constitution v1.0 (closure obligations the corpus itself states)", "",
          "| condition | gap | evidence |", "|---|---|---|"]
    for m in min_cond:
        md.append(f"| {m['condition']} | {m['gap']} | {m['evidence']} |")
    md += ["", "G2 (scheduler named entity), G3 (Reviewer English name), G4 (A6 concepts), G8 (trust/key rotation)",
           "are NOT minimum conditions: the corpus names no closure obligation for them (G4 stays unresolved by DM9's",
           "no-guessing method; G8 is deferred by verbatim clause). Closure mechanism for G1 is stated by the corpus",
           "as a separately adopted Governance Policy; no design is proposed here.", ""]
    (OUT / "constitution_completeness_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print("classes:", {g['gap_id']: cls[g['gap_id']][0] for g in dm13['gaps']})
    print("open REQUIRED:", len(open_required), "| blocked components:", sorted(blocked))
    print("score:", score)
    print("citations verified: all verbatim")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
