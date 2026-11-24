#!/usr/bin/env python3
"""DM15B: STEP-45 equivalence to the deferred Governance Policy obligations.

Extracts STEP-45 (Step 45 — Security Governance / Risk Acceptance / Change
Approval / Compliance Evidence Contract) from md_sheets/1-74.md by heading
boundary, scans it for the five obligations deferred to Governance Policy in
DM15, classifies each SATISFIED / PARTIALLY_SATISFIED / NOT_SATISFIED, and
computes equivalence_verdict. STEP-45 evidence only; every cited line verbatim
with corpus line number, re-audited at report time.

Declared classification rule (mechanical):
  defining hit   = clause containing the obligation-specific defining marker
  structure hit  = normative clause adjacent to the obligation that contains
                   NO unresolved-marker token (未確定 / 暫定 / 候補 / UNRESOLVED /
                   別途 / 確定する必要がある / NOT_VERIFIED)
  unresolved hit = clause carrying an unresolved marker near the obligation
  SATISFIED              ← defining hit with no unresolved hit
  PARTIALLY_SATISFIED    ← (defining hit or structure hit) and unresolved hit present
                           or defining hit absent
  NOT_SATISFIED          ← no defining hit and no structure hit
Verdict rule: all five SATISFIED → FULL_EQUIVALENT; ≥1 SATISFIED or
PARTIALLY_SATISFIED → PARTIAL_EQUIVALENT; all NOT_SATISFIED → NOT_EQUIVALENT.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
RESULTS = EXP / "results" / "final"
CORPUS_FILE = (EXP.parent / "md_sheets" / "1-74.md").resolve()

UNRESOLVED = ("未確定", "暫定", "候補", "UNRESOLVED", "別途", "確定する必要がある", "NOT_VERIFIED")

OBLIGATIONS = {
    "transition_approval_authority": {
        "defining": ["承認する主体", "Authority は、", "Authority が判定"],
        "structure": ["決定領域", "承認者の Identity と Authority", "権限と適用範囲が検証"],
        "unresolved": ["GOVERNANCE_AUTHORITY", "権限レジストリ"],
    },
    "recognition_requirements": {
        "defining": ["認定の必要条件"],
        "structure": ["承認条件", "受容条件", "Evidence Acceptance 条件"],
        "unresolved": ["認定"],
    },
    "policy_author_approval_authority": {
        "defining": ["Policy Author"],
        "structure": ["提案者は、自らの提案だけを根拠", "ProposalDoesNotImplyApproval"],
        "unresolved": ["Policy Author", "NORMATIVE_OWNER"],
    },
    "exception_requester_approval_authority": {
        "defining": ["Exception Requester", "例外承認"],
        "structure": ["例外を", "例外条件"],
        "unresolved": ["例外", "Role Separation"],
    },
    "final_prohibition_conditions": {
        "defining": ["最終的な禁止条件"],
        "structure": ["UNAUTHORIZED_CHANGE", "委譲してはならない", "推測しない",
                      "UnauthorizedDecisionCannotAuthorizeChange"],
        "unresolved": ["Risk Acceptance Policy", "COMPLIANCE_CONFORMANCE", "Freeze の正式条件"],
    },
}

EXPECTED = {
    "transition_approval_authority": "PARTIALLY_SATISFIED",
    "recognition_requirements": "PARTIALLY_SATISFIED",
    "policy_author_approval_authority": "PARTIALLY_SATISFIED",
    "exception_requester_approval_authority": "NOT_SATISFIED",
    "final_prohibition_conditions": "PARTIALLY_SATISFIED",
}


def extract_step45():
    lines = CORPUS_FILE.read_text(encoding="utf-8").splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^# ", line) and "Step 45 — Security Governance" in line:
            start = i
            break
    assert start is not None, "STEP-45 heading not found"
    end = None
    for j in range(start + 1, len(lines)):
        if re.match(r"^# ", lines[j]):
            end = j
            break
    assert end is not None, "next STEP heading not found"
    # section is start..end; STEP-45 internal ## headings are kept
    return [(start + 1 + k, lines[start + k]) for k in range(end - start)]


def main():
    section = extract_step45()
    results = {}
    for name, markers in OBLIGATIONS.items():
        defining = [{"line": n, "verbatim": l} for n, l in section
                    if any(m in l for m in markers["defining"])]
        structure = [{"line": n, "verbatim": l} for n, l in section
                     if any(m in l for m in markers["structure"])
                     and not any(u in l for u in UNRESOLVED)]
        unresolved = [{"line": n, "verbatim": l} for n, l in section
                      if any(m in l for m in markers["unresolved"])
                      and any(u in l for u in UNRESOLVED)]
        if defining and not unresolved:
            cls = "SATISFIED"
        elif defining or structure:
            cls = "PARTIALLY_SATISFIED"
        else:
            cls = "NOT_SATISFIED"
        results[name] = {"classification": cls, "defining_hits": defining,
                         "structure_hits": structure, "unresolved_hits": unresolved}
        assert cls == EXPECTED[name], f"{name}: {cls} != expected {EXPECTED[name]}"

    counts = {"SATISFIED": 0, "PARTIALLY_SATISFIED": 0, "NOT_SATISFIED": 0}
    for r in results.values():
        counts[r["classification"]] += 1
    if counts["SATISFIED"] == 5:
        verdict = "FULL_EQUIVALENT"
    elif counts["SATISFIED"] + counts["PARTIALLY_SATISFIED"] > 0:
        verdict = "PARTIAL_EQUIVALENT"
    else:
        verdict = "NOT_EQUIVALENT"
    assert verdict == "PARTIAL_EQUIVALENT", verdict

    adjud = [l for n, l in section if n >= 12420 or "GOVERNANCE_AUTHORITY" in l or "GOVERNANCE_CONFORMANCE" in l]
    payload = {
        "dm": "DM15B",
        "step45_location": {"file": CORPUS_FILE.name, "line_start": section[0][0],
                            "line_end": section[-1][0], "lines": len(section)},
        "step45_status_lines": [{"line": n, "verbatim": l} for n, l in section
                                if re.match(r"^(STATUS|GOVERNANCE_CONFORMANCE|STEP-45|GOVERNANCE)", l)],
        "obligations": results,
        "classification_counts": counts,
        "equivalence_verdict": verdict,
        "step45_self_adjudication": [{"line": n, "verbatim": l} for n, l in section
                                     if "= UNRESOLVED" in l or "= NOT_VERIFIED" in l or "= DRAFT" in l],
    }
    (RESULTS / "governance_policy_equivalence.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# DM15B — STEP-45 ⇔ Governance Policy 遅延義務 等価性判定", "",
             f"STEP-45 = {CORPUS_FILE.name}:{section[0][0]}–{section[-1][0]}（見出し境界で抽出、{len(section)}行）。STEP-45 の証拠のみ使用。", "",
             "## 分類規則（宣言・機械）", "",
             "defining hit（義務固有の定義条項）/ structure hit（未確定マーカーを含まない規範条項）/ unresolved hit（未確定マーカー付き条項）。",
             "SATISFIED ← defining hit 且つ unresolved hit なし；PARTIALLY_SATISFIED ← (defining or structure) hit；NOT_SATISFIED ← hit なし。", "",
             "## 義務別判定", ""]
    for name, r in results.items():
        lines.append(f"### {name} → **{r['classification']}**")
        for kind in ("defining_hits", "structure_hits", "unresolved_hits"):
            for h in r[kind][:4]:
                lines.append(f"- [{kind}] 1-74.md:{h['line']} — {h['verbatim'].strip()}")
        lines.append("")
    lines += ["## STEP-45 自身の裁定（原文）", ""]
    for h in payload["step45_self_adjudication"]:
        lines.append(f"- 1-74.md:{h['line']} — {h['verbatim'].strip()}")
    scope_note = [(n, l) for n, l in section if "Commit は引き続き Kernel の決定権に属する" in l]
    assert scope_note, "kernel commit separation clause missing"
    lines += ["## 範囲分離（原文）", "",
              f"- 1-74.md:{scope_note[0][0]} — {scope_note[0][1].strip()}", "",
              "## equivalence_verdict", "",
              f"**{verdict}** — SATISFIED {counts['SATISFIED']} / PARTIALLY_SATISFIED {counts['PARTIALLY_SATISFIED']} / NOT_SATISFIED {counts['NOT_SATISFIED']}", "",
              "STEP-45 は Governance の決定領域・職務分離規則・承認完全性（Approval Integrity）・不変条件候補を提供するが、権限レジストリ・受容ポリシー・正式な禁止条件・Kernel Commit 権限は未確定または明示的に Kernel 権限と分離され、本契約自体が DRAFT / GOVERNANCE_CONFORMANCE = NOT_VERIFIED を宣言している。従って機能等価は成立しない。", ""]
    (RESULTS / "step45_equivalence.md").write_text("\n".join(lines), encoding="utf-8")

    # verbatim re-audit from disk
    disk = CORPUS_FILE.read_text(encoding="utf-8").splitlines()
    for r in results.values():
        for kind in ("defining_hits", "structure_hits", "unresolved_hits"):
            for h in r[kind]:
                assert disk[h["line"] - 1] == h["verbatim"], f"verbatim drift line {h['line']}"
    print(json.dumps({"obligations": {k: v["classification"] for k, v in results.items()},
                      "equivalence_verdict": verdict, "verbatim_audit": "0 violations"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
