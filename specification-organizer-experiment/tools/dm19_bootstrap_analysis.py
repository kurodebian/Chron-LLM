#!/usr/bin/env python3
"""DM19: authority-of-authority adjudication — evidence only.

Classifies the absence of a ratification/adoption authority as
A intentional design / B unresolved gap / C external responsibility /
D bootstrapping problem. No solution design, no invented authorities.
"""
import json
from pathlib import Path

EXP = Path("/home/junu/Chron-LLM/specification-organizer-experiment")
REPO = Path("/home/junu/Chron-LLM")
SHEETS = sorted(REPO.glob("md_sheets/*.md"))
RESULTS = EXP / "results" / "final"


def sheet_lines(f):
    return (REPO / f).read_text(encoding="utf-8").splitlines()


def count_token(tok):
    n = 0
    for f in SHEETS:
        n += f.read_text(encoding="utf-8").count(tok)
    return n


EVIDENCE = {
    "anti_bootstrap": ("md_sheets/175-199.md", 19837,
                       "Bootstrap の実行主体には、Bootstrap だけを根拠とする Canonical History の書込み権限を与えない"),
    "anti_self_adoption": ("md_sheets/100-124.md", 12239,
                           "確定・採用済みとは扱わない"),
    "adoption_authority_open_question": ("md_sheets/175-199.md", 20513,
                                         "発行主体が対象の採用行為を実行する権限を持つか"),
    "adoption_conditions_open": ("md_sheets/1-74.md", 30586,
                                 "LSR-OPEN-20"),
    "kernel_commit_only": ("md_sheets/100-124.md", 114,
                           "Kernel のみが実施する"),
    "kernel_no_unverified_adoption": ("md_sheets/125-149.md", 16699,
                                      "LLM 提案の無検証採用"),
    "design_adoption_separation": ("md_sheets/1-74.md", 29421,
                                   "設計と規範採用を分離"),
    "formalization_pending_alignment": ("md_sheets/1-74.md", 29714,
                                        "整合性が確認されるまでは正式"),
    "deferral_obligation": ("md_sheets/100-124.md", 11197,
                            "別途採用された Governance Policy"),
    "policy_author_deferral": ("md_sheets/100-124.md", 11602,
                               "別途採用された"),
    "emergency_adopted_contract_condition": ("md_sheets/200-218.md", 15059,
                                             "別の採用済み契約が緊急権限を明示的に定義している場合"),
    "runtime_values_deferral": ("md_sheets/200-218.md", 9990,
                                "別途採用された規範契約で定義されなければ"),
}


def main():
    verbatim = {}
    for k, (f, ln, needle) in EVIDENCE.items():
        line = sheet_lines(f)[ln - 1].strip()
        assert needle in line, f"evidence mismatch {k}: {f}:{ln} — {line[:80]!r}"
        verbatim[k] = {"file": f, "line": ln, "text": line}

    presuppose_separately = count_token("別途採用された")
    presuppose_adopted = count_token("採用済み")
    assert presuppose_separately == 4 and presuppose_adopted >= 100

    dm14_md = (RESULTS / "constitution_completeness_report.md").read_text(encoding="utf-8")
    def gap_class(gid):
        for line in dm14_md.splitlines():
            if line.startswith(f"| {gid} "):
                return line.split("|")[2].strip()
        raise KeyError(gid)
    g1c, g5c = gap_class("G1"), gap_class("G5")
    dm9 = json.load(open(EXP / "results" / "dm9" / "authority_model.json"))
    a6 = [u["concept"] for u in dm9["unresolved_authority_concepts"] if u["classification"] == "A6 Undefined"]

    analysis = {
        "task": "DM19_AUTHORITY_OF_AUTHORITY_ADJUDICATION",
        "classification": {
            "primary": "C_EXTERNAL_RESPONSIBILITY",
            "components": {
                "A_intentional_boundary": {
                    "weight": "secondary (deliberate prohibitions, not a declaration of permanent absence)",
                    "evidence": ["anti_bootstrap", "anti_self_adoption",
                                 "kernel_no_unverified_adoption", "design_adoption_separation"],
                    "reading": "The corpus deliberately forbids internal authority-of-authorities "
                               "(Bootstrap cannot ground write authority; drafts cannot self-adopt; "
                               "Kernel is commit-only and must not adopt unverified proposals), but it "
                               "never declares the absence permanent."},
                "B_unresolved_gap": {
                    "weight": "secondary (holder identity explicitly OPEN)",
                    "evidence": ["adoption_authority_open_question", "adoption_conditions_open"],
                    "reading": "The adoption-authority question is posed as an open verification item, and "
                               "adoption approval conditions are tracked as OPEN (LSR-OPEN-20). DM14A keeps "
                               f"G1 {g1c}, G5 {g5c}; DM9 classifies "
                               f"{len(a6)} authority concepts as A6 Undefined."},
                "C_external_responsibility": {
                    "weight": "primary",
                    "evidence": ["deferral_obligation", "policy_author_deferral",
                                 "emergency_adopted_contract_condition", "runtime_values_deferral"],
                    "reading": f"Corpus presupposes adopted norms as external inputs: 別途採用された x{presuppose_separately}, "
                               f"採用済み x{presuppose_adopted}. Every operative contract says 'a separately adopted "
                               "Policy/contract defines this' — adoption is modeled as an act performed outside "
                               "the described system, by a subject the system only verifies (Authority Validator), "
                               "never grants."},
                "D_bootstrap_problem": {
                    "weight": "consequence of A+C",
                    "evidence": ["anti_bootstrap", "formalization_pending_alignment"],
                    "reading": "Circular dependency: Registry/approval authority comes from adopted governance; "
                               "governance adoption needs an authority-holding subject. The corpus explicitly "
                               "blocks the internal bootstrap path, so validity cannot emerge from within."},
            },
        },
        "counts": {"別途採用された": presuppose_separately, "採用済み": presuppose_adopted},
        "questions": {
            "Q1": ("Kernel authority is fact-finalization authority inside the system (100-124.md:114 Kernel のみが実施する; "
                   "sole-commit clause); norm adoption is deliberately separated from it (1-74.md:29421 設計と規範採用を分離; "
                   "125-149.md:16699 forbids Kernel-side unverified adoption). The corpus models the runtime as operating "
                   "under ALREADY adopted contracts — authority-of-authorities is a precondition, not a component."),
            "Q2": ("Yes — treated as blocking/pending, not as defect-to-repair: adoption authority is an open verification "
                   "question (175-199.md:20513), adoption approval conditions OPEN (LSR-OPEN-20), formalization withheld "
                   "pending alignment (1-74.md:29714), VERSION fields draft-only. No corpus line asks to define a "
                   "ratification authority internally."),
            "Q3": ("Yes — implicit external constitutional authority is assumed throughout: 別途採用された x4, 採用済み x143, "
                   "Authority Validator verifies pre-existing authority rather than granting it, "
                   "DEFERRED_WITH_AUTHORITY requires an already authority-holding subject."),
            "Q4": ("NO under current authorities only: holder undefined, self-adoption forbidden (100-124.md:12239), "
                   "Bootstrap-only authority forbidden (175-199.md:19837), role separation forbids one subject covering "
                   "all steps (100-124.md:2875). Validity requires the presupposed external adoption act."),
            "Q5": ("Mixed but evidence-weighted: the ABSENCE OF INTERNAL ratification authority is intentional "
                   "(explicit prohibitions + separation clauses); the ABSENCE OF ANY NAMED holder (internal or external) "
                   "is an unresolved specification gap (OPEN items). Overall: intentional external design with an "
                   "unfinished holder specification."),
        },
        "final_statement": ("The constitutional authority model of Chron-LLM is a closed fact-finalization system "
                            "(Kernel-only Canonical Commit) that deliberately forbids self-bootstrapping and "
                            "presupposes norm adoption as an external act performed by a pre-existing authority it "
                            "verifies but never grants — so the authority that would adopt the constitution itself "
                            "exists outside the corpus and is nowhere named."),
        "final_adjudication": {
            "bootstrap_classification": "C primary (external responsibility); A intentional boundary; B holder gap; D deadlock consequence",
            "intentionality": "internal absence intentional, holder absence unresolved",
            "external_authority": "assumed corpus-wide (4 explicit deferral lines, 143 adopted-contract presuppositions)",
            "constitutional_validity": "not achievable with currently defined authorities alone",
        },
        "verbatim_evidence": verbatim,
        "constraints_honored": {"solution_design": False, "authority_invention": False, "authority_assignment": False},
    }
    (RESULTS / "constitutional_bootstrap_analysis.json").write_text(
        json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")

    md = ["# DM19 Authority-of-Authority Adjudication (evidence only)", ""]
    md.append("## Classification")
    md.append("Primary: **C — external constitutional responsibility**, with components:")
    md.append("- A intentional boundary: anti-Bootstrap (175-199.md:19837), anti-self-adoption (100-124.md:12239), "
              "Kernel commit-only + no unverified adoption (100-124.md:114, 125-149.md:16699), design/adoption separation (1-74.md:29421)")
    md.append("- B unresolved gap: adoption authority posed as open verification question (175-199.md:20513), "
              "LSR-OPEN-20 adoption conditions OPEN, DM9 A6 Undefined concepts, DM14A G1/G5 gaps")
    md.append(f"- C external responsibility: 別途採用された x{presuppose_separately}, 採用済み x{presuppose_adopted}; "
              "authority is verified (Authority Validator), never granted")
    md.append("- D bootstrap deadlock: adoption needs authority, authority needs adoption; internal path explicitly forbidden")
    md.append("")
    md.append("## Q1 — complete Kernel authority, no ratification authority")
    md.append(analysis["questions"]["Q1"])
    md.append("")
    md.append("## Q2 — missing authority treated as a problem inside the corpus?")
    md.append(analysis["questions"]["Q2"])
    md.append("")
    md.append("## Q3 — implicit external constitutional authority?")
    md.append(analysis["questions"]["Q3"])
    md.append("")
    md.append("## Q4 — Constitution v1.0 valid with only currently defined authorities?")
    md.append(analysis["questions"]["Q4"])
    md.append("")
    md.append("## Q5 — intentional or accidental?")
    md.append(analysis["questions"]["Q5"])
    md.append("")
    md.append("## Final statement")
    md.append(analysis["final_statement"])
    (RESULTS / "authority_of_authority_adjudication.md").write_text("\n".join(md), encoding="utf-8")

    print(json.dumps({
        "bootstrap_classification": analysis["final_adjudication"]["bootstrap_classification"],
        "intentionality": analysis["final_adjudication"]["intentionality"],
        "external_authority": analysis["final_adjudication"]["external_authority"],
        "constitutional_validity": analysis["final_adjudication"]["constitutional_validity"],
        "final_adjudication": "authority-of-authorities is an external precondition the corpus verifies but never grants; holder unnamed = unresolved gap",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
