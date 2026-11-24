#!/usr/bin/env python3
"""DM16: unresolved elements blocking STEP-45 acceptance as Governance Policy v1.0.

Parses STEP-45 45.14 unresolved items + 45.15 status fields verbatim from
1-74.md, maps each item to referenced requirement / principle / kernel
component (from DM12 artifacts + DM13 closure_prerequisites + DM15B), probes
results/ artifacts for completion-evidence-elsewhere, computes readiness %
(rubric: SATISFIED=1.0, PARTIAL=0.5, NOT=0.0 over DM15B obligations) and
ratification-today verdict. Cited lines re-audited verbatim from disk.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
RESULTS = EXP / "results" / "final"
CORPUS = (EXP.parent / "md_sheets" / "1-74.md").resolve()
CORPUS2 = (EXP.parent / "md_sheets" / "175-199.md").resolve()

# item -> (referenced requirement source, principles, kernel component)
# requirement source: "step45:inline" = quoted from STEP-45 section itself,
# "closure:<gap>" = closure_prerequisites obligation_clause, "dm15ref" = verbatim
# clause from governance_policy_references.json
MAP = {
    "Governance Authority Registry": {
        "requirement": ("closure:G1", ["P8"], "adjudication_anchor"),
        "obligation": "transition_approval_authority",
        "probes": ["権限レジストリ", "Governance Authority Registry"],
    },
    "Role Separation": {
        "requirement": ("step45:inline:職務分離の例外", ["P8", "P4"], "adjudication_anchor"),
        "obligation": "exception_requester_approval_authority",
        "probes": ["職務分離"],
    },
    "Risk Taxonomy": {
        "requirement": ("dm15ref:重大度", ["P4"], "validation_gate_plane"),
        "obligation": "final_prohibition_conditions",
        "probes": ["重大度"],
    },
    "Risk Acceptance Policy": {
        "requirement": ("dm15ref:例外付き Closure", ["P1", "P2", "P9"], "commit_authority_boundary"),
        "obligation": "final_prohibition_conditions",
        "probes": ["Risk Acceptance"],
    },
    "Evidence Trust Model": {
        "requirement": ("step45:inline:Evidence Acceptance", ["P5", "P4"], "evidence_registry"),
        "obligation": "recognition_requirements",
        "probes": ["Evidence Trust", "Evidence Registry"],
    },
    "Approval Signature": {
        "requirement": ("closure:G8", ["P5"], "evidence_registry"),
        "obligation": "transition_approval_authority",
        "probes": ["署名"],
    },
    "Decision Revocation": {
        "requirement": ("step45:inline:承認の失効", ["P5", "P6"],
                        "authorization_revocation_propagation"),
        "obligation": "final_prohibition_conditions",
        "probes": ["失効", "revocation", "REVOKED"],
    },
    "Freeze Scope": {
        "requirement": ("step45:inline:Freeze の正式条件", ["P1"], "NONE_KERNEL"),
        "obligation": "transition_approval_authority",
        "probes": ["FROZEN", "Freeze"],
    },
    "Freeze Exit Criteria": {
        "requirement": ("step45:inline:Freeze の正式条件", ["P1"], "NONE_KERNEL"),
        "obligation": "transition_approval_authority",
        "probes": ["FROZEN"],
    },
    "Production Gate": {
        "requirement": ("step45:inline:Production Authorization", [], "NONE_KERNEL"),
        "obligation": None,
        "probes": ["PRODUCTION"],
    },
    "Compliance Mapping": {
        "requirement": ("corpus:adopt", [], "NONE_KERNEL"),
        "obligation": None,
        "probes": ["ratification"],
    },
    "Audit Independence": {
        "requirement": ("step45:inline:Audit Independence", ["P5"], "evidence_registry"),
        "obligation": None,
        "probes": ["監査", "Auditor"],
    },
    "Emergency Change": {
        "requirement": ("step45:inline:緊急時の兼務", ["P4"], "prohibition_guard_set"),
        "obligation": "exception_requester_approval_authority",
        "probes": ["緊急"],
    },
    "Decision Persistence": {
        "requirement": ("step45:inline:Kernel の決定権", ["P2", "P7", "P1"], "canonical_history_ledger"),
        "obligation": "transition_approval_authority",
        "probes": ["commit", "Commit"],
    },
    "Conflicting Decisions": {
        "requirement": ("closure:G7", ["P8", "P3"], "uncertainty_preservation"),
        "obligation": "transition_approval_authority",
        "probes": ["RECONCILIATION_CONFLICTED", "矛盾"],
    },
}

def extract_step45():
    lines = CORPUS.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if re.match(r"^# ", l) and "Step 45 — Security Governance" in l)
    end = next(j for j in range(start + 1, len(lines)) if re.match(r"^# ", lines[j]))
    return [(start + 1 + k, lines[start + k]) for k in range(end - start)]

def main():
    section = extract_step45()
    sec_txt = "\n".join(l for _, l in section)

    # 1) 45.14 unresolved items (numbered, verbatim)
    i14 = next(n for n, l in section if "45.14" in l and l.startswith("##"))
    items = []
    for n, l in section:
        if n > i14 and re.match(r"^\d+\. ", l):
            items.append((n, l.strip()))
        elif n > i14 and l.startswith("##"):
            break
    assert len(items) == 15, f"45.14 items = {len(items)}"

    # 2) 45.15 governance status fields (unaccepted ones)
    fields = [(n, l) for n, l in section
              if re.match(r"^[A-Z_\\]+ +\\= ", l)]
    gov_fields = [(n, l) for n, l in fields if any(
        t in l.replace("\\", "") for t in ("GOVERNANCE_AUTHORITY", "RISK_ACCEPTANCE_POLICY",
                         "EVIDENCE_ACCEPTANCE_RULES", "CHANGE_APPROVAL_CONTRACT",
                         "FREEZE_GATE", "PRODUCTION_AUTHORIZATION", "COMPLIANCE_CONFORMANCE"))]
    assert len(gov_fields) == 7, f"gov fields = {len(gov_fields)}"

    # 3) elsewhere-evidence probes over results artifacts (exclude DM15B/DM16 outputs)
    artifacts = []
    for d in sorted((EXP / "results").iterdir()):
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                if f.is_file() and f.suffix in (".json", ".lisp", ".md", ".txt") \
                   and "equivalence" not in f.name and "completeness_adjudication" not in f.name:
                    try:
                        artifacts.append((f, f.read_text(encoding="utf-8")))
                    except UnicodeDecodeError:
                        pass
    closure = json.load(open(RESULTS / "closure_prerequisites.json"))
    gmap = {g["gap_id"]: (g.get("closure_attribution_verbatim") or g["evidence"][0]["phrase"])
            for g in closure["blocking_gaps"]}
    assert all(gmap.values()), "empty closure attribution"
    assert {"G1", "G7", "G8"} <= set(gmap), "expected blocking gaps missing"
    c2 = CORPUS2.read_text(encoding="utf-8").splitlines()
    adopt = [(i + 1, l) for i, l in enumerate(c2) if "特定の契約・バージョンが、権限を持つ主体によって正式採用されたか" in l]
    assert adopt, "contract-adoption requirement clause missing"
    refs = json.load(open(RESULTS / "governance_policy_references.json"))
    pool = refs["governance_policy_references"] + refs["generic_policy_deferrals"]
    dm15b = json.load(open(RESULTS / "governance_policy_equivalence.json"))

    principles = json.load(open(RESULTS / "constitutional_principles.json"))["principles"]
    pstmt = {p["principle_id"]: (p.get("statement") or p.get("name") or "")[:80] for p in principles}
    outline = json.load(open(RESULTS / "governance_kernel_outline.json"))
    comp_names = [c["component"] for c in outline["components"]]
    assert "adjudication_anchor" in comp_names and "commit_authority_boundary" in comp_names
    assert not any("freeze" in c.lower() for c in comp_names), "freeze component exists?"
    assert not any("production" in c.lower() for c in comp_names), "production component exists?"

    results = {}
    for n, l in items:
        tm = re.match(r"^\d+\. (.+?) —", l)
        assert tm is not None, f"unparseable item line {n}"
        title = tm.group(1)
        m = MAP[title]
        kind, prs, comp = m["requirement"]
        if kind.startswith("step45:inline:"):
            frag = kind.split(":", 2)[2]
            req_line = [(ln, t) for ln, t in section if frag in t][0]
            requirement = f"1-74.md:{req_line[0]} — {req_line[1].strip()}"
        elif kind.startswith("closure:"):
            gap = kind.split(":")[1]
            requirement = f"closure_prerequisites {gap}: {gmap[gap]}"
        elif kind == "corpus:adopt":
            requirement = f"{CORPUS2.name}:{adopt[0][0]} — {adopt[0][1].strip()}"
        else:  # dm15ref
            frag = kind.split(":", 1)[1]
            req_line = next(r for r in pool if frag in r["verbatim"])
            requirement = f"{req_line['file']}:{req_line['line']} — {req_line['verbatim'].strip()}"
        hits = []
        for f, txt in artifacts:
            for tok in m["probes"]:
                if tok.lower() in txt.lower():
                    first = next(ln for ln in txt.splitlines() if tok.lower() in ln.lower())
                    hits.append({"file": str(f.relative_to(EXP)), "token": tok,
                                 "line_excerpt": first.strip()[:110]})
                    break
        results[title] = {
            "line": n, "verbatim": l,
            "referenced_requirement": requirement,
            "principles": [{"id": p, "statement": pstmt[p]} for p in prs],
            "kernel_component": comp,
            "obligation": m["obligation"],
            "obligation_class": dm15b["obligations"][m["obligation"]]["classification"] if m["obligation"] else None,
            "completion_evidence_elsewhere": hits[:3],
            "minimum_closure": l.split(" — ", 1)[1].strip(),
        }
    assert all(r["kernel_component"] in comp_names or r["kernel_component"] == "NONE_KERNEL"
               for r in results.values()), "component not in DM12 outline"

    score = {"SATISFIED": 1.0, "PARTIALLY_SATISFIED": 0.5, "NOT_SATISFIED": 0.0}
    readiness = sum(score[o["classification"]] for o in dm15b["obligations"].values()) / 5.0
    assert readiness == 0.4, readiness

    # ratification-today: adoption authority requirement clause (corpus) + circular dep
    unresolved_authority = [h["verbatim"] for h in dm15b["step45_self_adjudication"]
                            if "GOVERNANCE_AUTHORITY" in h["verbatim"].replace("\\", "")]
    assert unresolved_authority and "= UNRESOLVED" in unresolved_authority[0]
    dm14a = (RESULTS / "constitution_completeness_report.md").read_text(encoding="utf-8")
    assert "ratification" in dm14a and "G8" in dm14a and "DEFERRED" in dm14a
    ratified_today = False  # STATUS=DRAFT, ratification clauses measured 0 hits, adoption authority UNRESOLVED (circular)

    payload = {"dm": "DM16",
              "unresolved_item_count_45_14": len(items),
              "unaccepted_status_fields_45_15": [{"line": n, "verbatim": l} for n, l in gov_fields],
              "items": results,
              "closure_sequence_minimal": [
                  "Governance Authority Registry (45.14-1)",
                  "Role Separation bounds (45.14-2)",
                  f"Contract Adoption clause with authority ({CORPUS2.name}:{adopt[0][0]})",
                  "Conflicting Decisions rule (closure G7 obligation clause)",
              ],
              "dependency_order": [
                  "Registry before everything (45.5.2-6 承認主体の権限と適用範囲が検証されている; 45.9.1-1 Identity+Authority 検証)",
                  "Role Separation before exception/emergency items (11981)",
                  "Evidence Acceptance formalization before Freeze authorization (45.10.2 Evidence Acceptance が成立)",
                  "Adoption/ratification clause before COMPLIANCE_CONFORMANCE verification (G5)",
                  "Adoption clause before Governance Policy ratification signature",
                  "Approval Signature deferred with G8 (DM14A: G8 DEFERRED)",
              ],
              "completion_readiness_percent": 40,
              "readiness_rubric": "DM15B obligations SATISFIED=1.0 / PARTIAL=0.5 / NOT=0.0, mean over 5",
              "can_be_ratified_today": ratified_today,
              "ratification_blockers": [
                  {"verbatim": l, "file": CORPUS.name} for l in ["STATUS                  \\= DRAFT"]
              ] + [
                  {"evidence": unresolved_authority[0]},
                  {"evidence": f"{CORPUS2.name}:{adopt[0][0]} — {adopt[0][1].strip()}"},
                  {"evidence": "DM14A: ratification clause measured 0 hits across corpus"},
              ],
              "smallest_change": (
                  "三条の定義条項のみ: (1) Governance Authority Registry の承認権限定義・保存・失効方式、"
                  "(2) 職務分離の許容範囲定義、(3) 権限を持つ主体による正式採用条項の追加（175-199.md の採用要求条項に従う）。"
                  "残りの 12 項目は v1.0 採用の前提ではない（kernel outline に freeze/production コンポーネントなし、署名は G8 DEFERRED、"
                  "commit境界・失効伝播・矛盾保持は既に kernel 側証拠存在）。"),
              }
    (RESULTS / "step45_completeness_adjudication.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# DM16 — STEP-45 Completeness Adjudication（Governance Policy v1.0 採用阻害要素）", "",
             f"未解決項目数（45.14 原文）: **{len(items)}** ／ 未採用 status 欄（45.15）: **{len(gov_fields)}**", "",
             "| # | 未解決要素 | referenced requirement | principle | kernel component | elsewhere evidence | minimum closure |",
             "|---|---|---|---|---|---|---|"]
    for title, r in results.items():
        ev = "NONE" if not r["completion_evidence_elsewhere"] else "; ".join(
            h["file"].split("/")[-1] for h in r["completion_evidence_elsewhere"])
        lines.append(f"| {title} | {r['referenced_requirement'][:90]} | "
                     f"{', '.join(p['id'] for p in r['principles']) or '-'} | {r['kernel_component']} | {ev} | {r['minimum_closure']} |")
    lines += ["", "## 45.15 未採用欄（原文）", ""]
    for n, l in gov_fields:
        lines.append(f"- 1-74.md:{n} — {l.strip()}")
    lines += ["", "## Closure sequence（最小）", ""]
    for s in payload["closure_sequence_minimal"]:
        lines.append(f"1. {s}")
    lines += ["", "## Dependency order", ""]
    for d in payload["dependency_order"]:
        lines.append(f"- {d}")
    lines += ["", "## Readiness", "",
              f"**{payload['completion_readiness_percent']}%**（rubric: {payload['readiness_rubric']}）", "",
              "## can STEP-45 be ratified today?", "",
              "**NO**", ""]
    for b in payload["ratification_blockers"]:
        lines.append(f"- {b.get('evidence') or b['verbatim']}")
    lines += ["", "## Smallest possible change", "", payload["smallest_change"], ""]
    (RESULTS / "step45_completeness_adjudication.md").write_text("\n".join(lines), encoding="utf-8")

    # verbatim re-audit
    disk = CORPUS.read_text(encoding="utf-8").splitlines()
    for r in results.values():
        assert disk[r["line"] - 1].strip() == r["verbatim"], f"verbatim drift line {r['line']}"
    print(json.dumps({"unresolved_item_count": len(items), "status_fields": len(gov_fields),
                      "readiness_percent": payload["completion_readiness_percent"],
                      "can_be_ratified_today": ratified_today,
                      "elsewhere_evidence": {t: (len(r['completion_evidence_elsewhere']) > 0)
                                             for t, r in results.items()},
                      "verbatim_audit": "0 violations"}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
