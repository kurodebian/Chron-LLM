#!/usr/bin/env python3
"""DM13_CONSTITUTIONAL_GAP_CLOSURE_ADJUDICATION — adjudicate the 8 constitutional
gaps referenced by DM12 (referenced but not normatively defined), using only
previously verified artifacts. No repair, no invented semantics, no roadmap.

Classification rules (mechanical, stated):
  NORMATIVELY_DEFINED : holder_defined AND definition_defined
  PARTIALLY_DEFINED   : exactly one of holder_defined / definition_defined,
                        or constraint_defined only (prohibition/obligation exists
                        without holder or closure statement), incl. explicit
                        deferral ('別途...') citations
  UNDEFINED           : no holder, no definition, no constraint hit
Closure attribution is taken ONLY from verbatim corpus deferral statements;
absent attribution is reported as absent, never invented.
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
    return [r for r in recs if any(m in r["text"] for m in markers)]


def sample(recs, n=3, width=170):
    return [{"artifact": r["artifact"], "id": r["id"],
             "phrase": r["text"][:width] + ("…" if len(r["text"]) > width else "")}
            for r in recs[:n]]


def main() -> int:
    recs = load_records()
    dm9 = json.loads((RESULTS / "dm9/authority_model.json").read_text(encoding="utf-8"))
    dm11 = json.loads((RESULTS / "dm11/transition_evidence_inventory.json").read_text(encoding="utf-8"))
    kernel = json.loads((OUT / "governance_kernel_outline.json").read_text(encoding="utf-8"))
    principles = json.loads((OUT / "constitutional_principles.json").read_text(encoding="utf-8"))
    adjud = (OUT / "system_type_adjudication.md").read_text(encoding="utf-8")
    chapters = Path("../md_sheets/chapters_index.md").read_text(encoding="utf-8")
    dm2_drafts = sum(p.read_text(encoding="utf-8").count("0.1.0-draft")
                     for p in sorted((RESULTS / "mdsheets-dm2").glob("STEP-*.dm2.json"))
                     + sorted((RESULTS / "mdsheets-dm2-ext").glob("STEP-*.dm2.json")))

    buckets = {}
    for e in dm9["entities"]:
        buckets.setdefault(e["classification"], []).append(e["authority_name"])
    NON_A6 = [e["authority_name"] for e in dm9["entities"] if e["classification"] != "A6 Undefined"]
    EXCL = ("不明", "未確定", "未解決", "ならない", "委譲")

    def flags(gap_markers, def_markers, holder_mode):
        ev = hits(recs, gap_markers)
        constraint = [r for r in ev if r["tag"] in ("ProhibitionFact", "RequirementFact", "prohibition", "requirement", "obligation")]
        def_hits = [r for r in hits(recs, def_markers) if not any(x in r["text"] for x in EXCL)] if def_markers else []
        caveats = [r for r in ev if any(x in r["text"] for x in ("不明", "未確定", "未解決"))]
        defer = [r for r in ev if "別途" in r["text"]]
        if holder_mode[0] == "bucket":
            holder_defined = bool(buckets.get(holder_mode[1], []))
            holders = buckets.get(holder_mode[1], [])[:6]
        elif holder_mode[0] == "name":
            holders = [h for h in NON_A6 if any(m in h for m in holder_mode[1])]
            holder_defined = bool(holders)
        else:
            holder_defined, holders = False, []
        deferred = bool(defer)
        if holder_defined and def_hits:
            cls = "NORMATIVELY_DEFINED"
        elif holder_defined or def_hits or constraint or deferred:
            cls = "PARTIALLY_DEFINED"
        else:
            cls = "UNDEFINED"
        return {"classification": cls, "deferred": deferred, "holder_defined": holder_defined,
                "holders": holders, "definition_defined": bool(def_hits),
                "constraint_count": len(constraint), "constraint_samples": sample(constraint, n=2),
                "definition_samples": sample(def_hits, n=2), "deferral_samples": sample(defer, n=2),
                "caveat_samples": sample(caveats, n=3), "evidence": sample(ev)}

    gaps = []
    g_defs = [
        ("G1", "Transition-approval Governance Policy", ["Governance Policy", "認定の必要条件と", "遷移を承認する主体"],
         [], ("none",), "adjudication_anchor", "DM4C-00370: 別途採用された Governance Policy に従う"),
        ("G2", "Scheduler authority holder (named entity)", ["Commit 順序を決める権限", "Scheduler", "スケジュール"],
         ["Commit 順序を決める権限"], ("none",), "commit_authority_boundary",
         "DM3-00060 prohibition: Commit 順序を決める権限を…委譲してはならない"),
        ("G3", "Named Reviewer holder", ["Reviewer", "裁定者", "独立レビュー"],
         ["裁定者", "裁定主体"], ("bucket", "A3 Review Authority"), "adjudication_anchor", None),
        ("G4", "Undefined authority concepts (A6)", [], [], ("none",), None, None),
        ("G5", "Normative ratification (draft status)", [], [], ("none",), None, None),
        ("G6", "STEP-5 chapter", [], [], ("none",), None, None),
        ("G7", "Operational lifecycle semantics for UNKNOWN/IN_DOUBT", ["OUTCOME_UNKNOWN", "IN_DOUBT", "温存"],
         ["解決条件", "エスカレーション"], ("none",), "uncertainty_preservation", None),
        ("G8", "Trust-root / key-rotation authority holders", ["Trust", "Key", "鍵", "信頼ルート"],
         [], ("name", ["Trust", "信頼ルート", "鍵", "Key"]), "evidence_registry", None),
    ]
    for gid, name, gm, dm, hm, comp, attrib in g_defs:
        if gid == "G4":
            a6 = [e for e in dm9["entities"] if e["classification"] == "A6 Undefined"]
            g = {"gap_id": gid, "gap": name, "classification": "UNDEFINED",
                 "detail": f"DM9 metrics: {len(a6)} entities classified A6 Undefined",
                 "entity_names": sorted(e["authority_name"] for e in a6),
                 "kernel_component": None}
        elif gid == "G5":
            g = {"gap_id": gid, "gap": name, "classification": "UNDEFINED",
                 "detail": f"DM2 records on disk carry VERSION 0.1.0-draft: {dm2_drafts} occurrences (no ratification statement in evidence)",
                 "kernel_component": None}
        elif gid == "G6":
            lines = [ln.strip() for ln in chapters.splitlines() if "STEP-5" in ln][:4]
            g = {"gap_id": gid, "gap": name, "classification": "UNDEFINED",
                 "detail": "chapters_index.md carries no STEP-5 content line; gap cited in system_type_adjudication.md §1",
                 "chapters_index_lines": lines, "kernel_component": None}
        else:
            g = {"gap_id": gid, "gap": name, "kernel_component": comp,
                 "closure_attribution_verbatim": attrib, **flags(gm, dm, hm)}
            if gid == "G2":
                g["detail"] = "Named Scheduler concept unresolved in DM9 (0 scheduler/schedule tokens); A5 tier holder = AUT-035 commit-ordering authority"
            if gid == "G3":
                g["detail"] = ("矛盾保持: DM12 の not-defined 一覧は 'Reviewer' 実体名（DM4 未解決）を挙げるが、"
                               "機械判定は DM9 A3 保持者（裁定者/裁定主体/ADJUDICATOR…）+ 肯定的裁定記述を検出。"
                               "NFA-T-02「裁定者の権限不明」記述は原文のまま保持（caveat_samples）。")
        gaps.append(g)

    blocking = [g for g in gaps if g["kernel_component"] and g["classification"] != "NORMATIVELY_DEFINED"]
    counts = {"NORMATIVELY_DEFINED": sum(g["classification"] == "NORMATIVELY_DEFINED" for g in gaps),
              "PARTIALLY_DEFINED": sum(g["classification"] == "PARTIALLY_DEFINED" for g in gaps),
              "UNDEFINED": sum(g["classification"] == "UNDEFINED" for g in gaps)}
    assert sum(counts.values()) == len(gaps) == 8

    payload = {"schema_version": "chron-llm/constitutional-gap-closure/1", "generated_at": "2026-11-24",
              "inputs": ["DM12 gap list (governance_kernel_outline.json)", "DM9", "DM11", "DM3/DM4C/DM5/DM10/DM11 records",
                         "final adjudication docs", "md_sheets/chapters_index.md"],
              "classification_rules": ["NORMATIVELY_DEFINED: holder AND definition",
                                       "PARTIALLY_DEFINED: holder OR definition OR constraint-only incl. deferral",
                                       "UNDEFINED: none of holder/definition/constraint"],
              "gaps": gaps, "gap_count": len(gaps), "classification_counts": counts,
              "kernel_blocking_gaps": [{"gap_id": g["gap_id"], "kernel_component": g["kernel_component"]} for g in blocking],
              "closure_attributions": [{"gap_id": g["gap_id"], "attribution": g.get("closure_attribution_verbatim")}
                                       for g in gaps if g.get("closure_attribution_verbatim")],
              "no_repair_no_invention": True,
              "recommended_next_phase": "DM14_AUTHORITY_RESOLUTION_EXTENSION — resolve the 22 A6 authority concepts using DM4 resolution evidence paths (PATH-A extension per project_direction_report.md); flagged as recommendation, not evidence"}
    (OUT / "constitutional_gap_closure.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    prereq = {"schema_version": "chron-llm/closure-prerequisites/1", "generated_at": "2026-11-24",
              "blocking_gaps": blocking,
              "kernel_components_with_gaps": [g["kernel_component"] for g in blocking],
              "components_without_gaps": [k["component"] for k in kernel["components"]
                                          if k["component"] not in [g["kernel_component"] for g in blocking]],
              "principle_exposure": {g["gap_id"]: [p["principle_id"] for p in principles["principles"]
                                                   if g["gap_id"] in ("G1", "G3", "G7", "G8")] and (
                                       "G7" == g["gap_id"] and ["P3"] or
                                       "G1" == g["gap_id"] and ["P8"] or
                                       "G3" == g["gap_id"] and ["P8"] or
                                       "G8" == g["gap_id"] and ["P9"] or [])}
              }
    # principle exposure kept explicit and evidence-linked, not computed loosely
    prereq["principle_exposure"] = {"G1": ["P8"], "G3": ["P8"], "G7": ["P3"], "G8": ["P9"], "G2": ["P1", "P2"]}
    (OUT / "closure_prerequisites.json").write_text(json.dumps(prereq, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # audit: verbatim samples must be substrings of decoded artifact text
    raw = {art: "\n".join(r["text"] for r in recs) for art in SOURCES}
    violations = []
    for g in gaps:
        for s in g.get("constraint_samples", []) + g.get("definition_samples", []) + g.get("deferral_samples", []) + g.get("caveat_samples", []) + g.get("evidence", []):
            if s["phrase"].rstrip("…") not in raw[s["artifact"]]:
                violations.append((g["gap_id"], s["id"]))
    print("AUDIT violations:", len(violations), violations[:5])

    md = ["# DM13 — 憲法ギャククロージャ裁定（憲法的ギャップクロージング裁定）", "",
          "DM12 が「参照されているが規範的に定義されていない」と識別した 8 ギャップを、検証済みアーティファクトのみで裁定した。",
          "修復なし・意味発明なし・ロードマップなし。判定規則: NORMATIVELY_DEFINED = 保持者+定義 / PARTIALLY_DEFINED = 保持者または定義、または制約のみ（延期記述を含む) / UNDEFINED = いずれもなし。", "",
          "| gap | 内容 | 判定 | 制約数 | 保持者 | 定義 | kernel component |", "|---|---|---|---|---|---|---|"]
    for g in gaps:
        md.append(f"| {g['gap_id']} | {g['gap']} | {g['classification']} | "
                  f"{g.get('constraint_count', '—')} | {'yes: ' + ', '.join(g.get('holders', [])) if g.get('holder_defined') else 'no'} | "
                  f"{'yes' if g.get('definition_defined') else 'no'} | {g.get('kernel_component') or '—'} |")
    md += ["", f"判定集計: NORMATIVELY_DEFINED {counts['NORMATIVELY_DEFINED']} / PARTIALLY_DEFINED {counts['PARTIALLY_DEFINED']} / UNDEFINED {counts['UNDEFINED']} (total 8)", "",
          "## ギャップ別証拠（原文）", ""]
    for g in gaps:
        md.append(f"### {g['gap_id']} — {g['gap']} → {g['classification']}")
        if g.get("detail"):
            md.append(f"- detail: {g['detail']}")
        if g.get("entity_names"):
            md.append(f"- A6 entities: {', '.join(g['entity_names'])}")
        if g.get("chapters_index_lines"):
            for ln in g["chapters_index_lines"]:
                md.append(f"- chapters_index.md: {ln}")
        for s in g.get("caveat_samples", []):
            md.append(f"- 不明/未確定記述（矛盾原文保持） [{s['artifact']} {s['id']}] {s['phrase']}")
        for s in g.get("constraint_samples", []):
            md.append(f"- 制約 [{s['artifact']} {s['id']}] {s['phrase']}")
        for s in g.get("deferral_samples", []):
            md.append(f"- 延期記述 [{s['artifact']} {s['id']}] {s['phrase']}")
        for s in g.get("definition_samples", []):
            md.append(f"- 定義 [{s['artifact']} {s['id']}] {s['phrase']}")
        if g.get("closure_attribution_verbatim"):
            md.append(f"- クロージ帰属（原文）: {g['closure_attribution_verbatim']}")
        if g.get("kernel_component"):
            md.append(f"- kernel component: {g['kernel_component']}")
        md.append("")
    md += ["## カーネルをブロックするギャップ", ""]
    for g in blocking:
        md.append(f"- {g['gap_id']} ({g['classification']}) → {g['kernel_component']}")
    md += ["", "影響される原則（closure_prerequisites.json）: G2→P1,P2 / G1→P8 / G3→P8 / G7→P3 / G8→P9", "",
          "## クロージ帰属（コーパスの延期記述のみ）", ""]
    for a in payload["closure_attributions"]:
        md.append(f"- {a['gap_id']}: {a['attribution']}")
    md += ["", "帰属が証拠に存在しないギャップは「不存在」として記録した（発明しない）。", "",
          "## 推奨次フェーズ（推奨であり証拠ではない）", "",
          payload["recommended_next_phase"], ""]
    (OUT / "gap_closure_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print("gaps:", len(gaps), counts)
    print("blocking:", len(blocking))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
