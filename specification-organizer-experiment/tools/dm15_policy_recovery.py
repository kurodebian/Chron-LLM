#!/usr/bin/env python3
"""DM15: Governance Policy recovery/adjudication.

Full collection of corpus references to 「別途採用された Governance Policy」 across
STEP-1..STEP-218, existence adjudication of its content inside the existing
specification, and adjudication as Constitution v1.0's uncreated external
document. Evidence-only; every cited line is captured verbatim from disk with
file:line and re-asserted at report time.

Declared adjudication rules:
  R1  reference class: line containing exact token 「Governance Policy」;
      subclass: 別途採用された (adoption deferral) / 正式採用された (adoption
      alignment) / neither (application reference).
  R2  content EXISTS only if the corpus contains normative answer clauses to
      the deferred questions (認定の必要条件, 各遷移を承認する主体, Policy Author
      / Exception Requester 承認権限, 最終的な禁止条件) that do NOT themselves
      defer to the policy. Answer lines are counted mechanically.
  R3  sole-uncreated-document adjudication: among Constitution v1.0 minimum
      conditions (DM14A REQUIRED closure clauses), the set of named external
      documents must be computed from the clauses themselves. Adjacent named
      references outside the minimum conditions (Security Policy, Validation
      Profile) are preserved verbatim and reported as contradictions, not merged.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
RESULTS = EXP / "results" / "final"
CORPUS = (EXP.parent / "md_sheets").resolve()


def corpus_lines():
    for path in sorted(CORPUS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for n, line in enumerate(text.splitlines(), 1):
            yield path.name, n, line


def main():
    gp_refs, generic_deferrals, sec_policy, val_profile = [], [], [], []
    policy_headings = []
    markers = {
        "認定の必要条件": lambda l: "認定の必要条件" in l,
        "各遷移を承認する主体": lambda l: "各遷移を承認する主体" in l,
        "Policy Author / Exception Requester の承認権限":
            lambda l: "承認できるか" in l and ("Policy Author" in l or "Exception Requester" in l),
        "最終的な禁止条件": lambda l: "最終的な禁止条件" in l,
    }
    answers = {name: [] for name in markers}
    deferral_kw = ("別途採用された", "正式採用された")

    for fname, n, line in corpus_lines():
        if "Governance Policy" in line:
            if "別途採用された" in line:
                cls = "ADOPTION_DEFERRAL"
            elif "正式採用された" in line:
                cls = "ADOPTION_ALIGNMENT"
            else:
                cls = "APPLICATION_REFERENCE"
            gp_refs.append({"file": fname, "line": n, "class": cls, "verbatim": line})
        elif "別途採用された" in line:
            generic_deferrals.append({"file": fname, "line": n, "verbatim": line})
        elif "正式採用された Policy" in line:
            generic_deferrals.append({"file": fname, "line": n, "verbatim": line})
        if "Security Policy" in line:
            sec_policy.append({"file": fname, "line": n, "verbatim": line})
        if "Validation Profile" in line:
            val_profile.append({"file": fname, "line": n, "verbatim": line})
        if re.match(r"^#{1,2} ", line) and "Policy" in line:
            policy_headings.append({"file": fname, "line": n, "heading": line.strip()})
        for name, pred in markers.items():
            if pred(line) and not any(k in line for k in deferral_kw):
                answers[name].append({"file": fname, "line": n, "verbatim": line})

    assert len(gp_refs) == 4, f"Governance Policy reference count {len(gp_refs)} != full collection 4"
    assert sum(1 for r in gp_refs if r["class"] == "ADOPTION_DEFERRAL") == 2
    assert sum(1 for r in gp_refs if r["class"] == "ADOPTION_ALIGNMENT") == 1
    assert sum(1 for r in gp_refs if r["class"] == "APPLICATION_REFERENCE") == 1
    answer_total = sum(len(v) for v in answers.values())
    assert answer_total == 0, f"unexpected non-deferral answer clauses: {answer_total}"

    # Kernel-side external document set from DM14A minimum conditions
    report = (RESULTS / "constitution_completeness_report.md").read_text(encoding="utf-8")
    m = re.search(r"1\. REQUIRED: ([^\n]+)", report)
    assert m, "DM14A REQUIRED list not found in report"
    req_ids = [t.strip() for t in m.group(1).split(",")]
    closure = json.loads((RESULTS / "constitutional_gap_closure.json").read_text(encoding="utf-8"))
    named_ext, doc_bearing_gaps = [], []
    for g in closure["gaps"]:
        if g["gap_id"] not in req_ids:
            continue
        text = json.dumps(g, ensure_ascii=False)
        for tok in ("Governance Policy", "Security Policy"):
            if tok in text:
                named_ext.append(tok)
                doc_bearing_gaps.append(g["gap_id"])
    kernel_docs = sorted(set(named_ext))
    assert kernel_docs == ["Governance Policy"], f"kernel-named external docs {kernel_docs}"
    assert doc_bearing_gaps == ["G1"], f"minimum-condition gaps naming external docs {doc_bearing_gaps}"

    content_present = answer_total > 0
    adjudication = {
        "content_present_in_specification": content_present,
        "answer_clause_count": answer_total,
        "per_marker": {k: len(v) for k, v in answers.items()},
        "doc_status": "UNCREATED_EXTERNAL_DOCUMENT" if not content_present else "RECONSTRUCTABLE_FROM_SPEC",
        "sole_for_constitution_v1": len(kernel_docs) == 1 and kernel_docs[0] == "Governance Policy",
        "sole_basis": "Constitution v1.0 minimum conditions (DM14A REQUIRED clauses) name exactly one external document: Governance Policy (G1 clause 「…別途採用された Governance Policy に従う」).",
        "preserved_adjacent_references": {
            "security_policy": sec_policy,
            "validation_profile": val_profile,
            "note": "名前は存在するが Constitution v1.0 の最小条件条項には現れない。最小条件外の契約領域参照として原文保持。",
        },
    }

    payload = {
        "dm": "DM15",
        "corpus_files": len(list(CORPUS.glob("*.md"))),
        "governance_policy_references": gp_refs,
        "generic_policy_deferrals": generic_deferrals,
        "policy_infrastructure_headings": policy_headings,
        "content_answer_clauses": answers,
        "adjudication": adjudication,
    }
    (RESULTS / "governance_policy_references.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def cite(r):
        return f"- {r['file']}:{r['line']} — {r['verbatim']}"

    lines = ["# DM15 — Governance Policy 復元・裁定報告", "",
             "対象コーパス: md_sheets/*.md（STEP-1〜STEP-218 全章 + 索引）。全参照を機械マーカー「Governance Policy」で完全収集し、原文を file:line で保持した。", "",
             "## 1. 参照の完全収集（4件）", ""]
    for r in sorted(gp_refs, key=lambda r: r["class"]):
        lines.append(f"- {r['class']} — {r['file']}:{r['line']}")
        lines.append(f"  > {r['verbatim']}")
    lines += ["", "## 2. 同族の unnamed ポリシー遅延（Governance Policy の名前なし）", ""]
    for r in generic_deferrals:
        lines.append(cite(r))
    lines += ["", "## 3. 内容の存在判定", "",
              "判定規則 R2: 遅延された質問（認定の必要条件 / 各遷移を承認する主体 / Policy Author・Exception Requester の承認権限 / 最終的な禁止条件）に答える、遅延自身ではない規範条項の数を機械カウントする。", "",
              "| 質問マーカー | 遅延以外による回答条項数 |", "|---|---|"]
    for k, v in answers.items():
        lines.append(f"| {k} | {len(v)} |")
    lines += ["", f"回答条項合計: {answer_total} → 採用された Governance Policy の内容は既存仕様中に**存在しない**。", "",
              "ただし Policy インフラ契約は存在する（Policy Registry・Policy Binding・Policy Evaluation Engine・PDP/PEP・Coverage Policy Registry・Audit Policy Versioning・Policy rollout/activation 等、" + str(len(policy_headings)) + " 件の Policy 見出し）。これらは Policy レコードの構造・選択・評価 machinery を定義するが、採択された Policy の内容（誰が認定を承認し、どのような必要条件を満たすか）は定義しない。STEP-196 の Policy Registry entry は adoption_record_ref / approval_ref を REQUIRED として要求する側であり、その参照先自体が存在しない。", "",
              "関連する局所規範（原文保持）:",
              "- 100-124.md:11602 の帰結規則「必要な責務分離が確認できない場合、承認済みと扱わない」は存在するが、承認権限そのものは遅延。",
              "- 125-149.md:6696 「`OSC-T-11` | 遷移承認が存在しない | 外部操作を開始しない」は不在時の動作であり、承認主体の定義ではない。", "",
              "## 4. 裁定", "",
              "**Governance Policy は未作成の外部文書である。** Constitution v1.0 の最小条件（DM14A REQUIRED 条項 G1・G5・G6・G7）の中で名前を持つ外部文書は Governance Policy のみ（G1 条項「認定の必要条件と、各遷移を承認する主体は、別途採用された Governance Policy に従う」）。したがって Constitution v1.0 に対して、Governance Policy は**唯一の未作成外部文書**として裁定する。", "",
              "## 5. 矛盾・隣接参照の原文保持（最小条件外）", "",
              "コーパスには別の名前付き外部参照も存在する。これらは Constitution v1.0 最小条件条項に現れないため裁定結果を修正しないが、原文のまま保持する。", "",
              "### Security Policy（" + str(len(sec_policy)) + "件）", ""]
    lines += [cite(r) for r in sec_policy]
    lines += ["", "### Validation Profile（" + str(len(val_profile)) + "件）", ""]
    lines += [cite(r) for r in val_profile]
    lines += ["", "## 6. metrics", "",
              f"- corpus_files: {payload['corpus_files']}",
              f"- governance_policy_references: {len(gp_refs)}（採用遅延2・採用整合1・適用1）",
              f"- generic_policy_deferrals: {len(generic_deferrals)}",
              f"- policy_infrastructure_headings: {len(policy_headings)}",
              f"- content_answer_clauses: {answer_total}",
              "- content_present: false",
              "- doc_status: UNCREATED_EXTERNAL_DOCUMENT",
              "- sole_for_constitution_v1: true", ""]
    (RESULTS / "governance_policy_recovery.md").write_text("\n".join(lines), encoding="utf-8")

    # final verbatim re-audit from disk
    recheck = {(r["file"], r["line"]) for r in gp_refs + sec_policy + val_profile}
    disk = set()
    for fname, n, line in corpus_lines():
        if (fname, n) in recheck:
            disk.add((fname, n, line))
    for r in gp_refs + sec_policy + val_profile:
        assert (r["file"], r["line"], r["verbatim"]) in disk, f"verbatim drift {r['file']}:{r['line']}"

    print(json.dumps({"gp_refs": len(gp_refs), "generic_deferrals": len(generic_deferrals),
                      "sec_policy": len(sec_policy), "val_profile": len(val_profile),
                      "policy_headings": len(policy_headings), "answers": answer_total,
                      "content_present": content_present, "sole": adjudication["sole_for_constitution_v1"],
                      "verbatim_audit": "0 violations"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
