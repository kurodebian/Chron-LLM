#!/usr/bin/env python3
"""DM18: constitution ratification analysis — evidence only.

Identifies subjects linked to adoption/approval/ratification/authoritative
acceptance/constitutional acceptance, classifies authority sufficiency, and
answers whether ratification events can occur using only existing corpus
evidence. No new authorities, no invented holders, no procedures.
"""
import json
import re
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


# --- PART 1: subjects explicitly linked to adoption/approval/ratification/
#     authoritative acceptance/constitutional acceptance ---
SUBJECTS = [
    {"subject": "Kernel", "linked_to": ["commit finalization", "approval authority root"],
     "classification": "DEFINED",
     "evidence": [("md_sheets/1-74.md", 25600), ("md_sheets/1-74.md", 8605)],
     "note": "唯一の権限主体 for Canonical Commit (AUT-033, ADL-INV-01); corpus never links Kernel "
             "to formal adoption of a normative document."},
    {"subject": "Commit ordering authority (AUT-035)", "linked_to": ["commit ordering guard"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/1-74.md", 8605)],
     "note": "functional holder defined; named entity is DM13 OPTIONAL gap G2."},
    {"subject": "発行主体 (issuer subject, AUT-025)", "linked_to": ["adoption act authority"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/100-124.md", 11586)],
     "note": "corpus requires 発行主体が対象の採用行為を実行する権限を持つか (authority verification "
             "question); no holder named."},
    {"subject": "承認主体 (approval subject, AUT-021)", "linked_to": ["approval"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/1-74.md", 12032)],
     "note": "authority+scope verification requirement exists; holder unspecified."},
    {"subject": "認可主体 (authorization subject, AUT-026)", "linked_to": ["authorization"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [],
     "note": "scope-validity + revocation-reference requirements from DM9 entity scope text; holder unspecified."},
    {"subject": "受入主体 (acceptance subject, ENT-227)", "linked_to": ["authoritative acceptance", "risk acceptance"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/1-74.md", 12085)],
     "note": "ACCEPTED_FOR_SCOPE / ACCEPTED semantics name 権限を持つ受入主体; holder unspecified."},
    {"subject": "裁定主体 / 裁定者 (adjudication subject)", "linked_to": ["adjudication"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/1-74.md", 13100), ("md_sheets/100-124.md", 7101)],
     "note": "role exists with verification requirements (AG-177-02); qualification/delegation scope open "
             "(NFA-OPEN-01); 裁定権限 unresolved across STEP-48/156/172 open items."},
    {"subject": "Policy Author", "linked_to": ["policy approval"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/100-124.md", 11602)],
     "note": "approval power deferred to separately adopted Governance Policy (verbatim)."},
    {"subject": "Exception Authority", "linked_to": ["exception approval"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/100-124.md", 11586)],
     "note": "role defined (指定された範囲の例外を承認できる権限主体); holder unspecified."},
    {"subject": "Emergency Authority", "linked_to": ["emergency approval"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/1-74.md", 10619)],
     "note": "contract item 13 heading (権限と制約); holder unspecified."},
    {"subject": "Trust Policy 発行・改訂・承認主体", "linked_to": ["trust policy approval"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [("md_sheets/100-124.md", 21400)],
     "note": "explicitness required; none named."},
    {"subject": "検証者 (validator, ENT-229)", "linked_to": ["independent verification"],
     "classification": "PARTIALLY_DEFINED",
     "evidence": [],
     "note": "independence requirements open (RSC-OPEN-19 per DM9 entity scope)."},
    {"subject": "Governance Policy adoption authority (権限を持つ主体)", "linked_to": ["adoption/ratification"],
     "classification": "UNDEFINED",
     "evidence": [("md_sheets/175-199.md", 19952)],
     "note": "corpus requires adoption by 権限を持つ主体; no holder defined anywhere (0 named holders)."},
    {"subject": "Constitution ratification subject", "linked_to": ["constitutional acceptance"],
     "classification": "UNDEFINED",
     "evidence": [("md_sheets/1-74.md", 30586)],
     "note": "ratify/ratified/ratification tokens: 0 corpus hits; LSR-OPEN-20 lists adoption approval "
             "conditions as OPEN; 75-99 sheets carry 'Normative adoption: NOT AUTHORIZED'."},
    {"subject": "Reviewer (entity name)", "linked_to": ["review acceptance"],
     "classification": "UNDEFINED",
     "evidence": [],
     "note": "DM9: no entity named Reviewer; only レビュー/独立レビュー statements (gap G3)."},
    {"subject": "Scheduler", "linked_to": ["schedule authority"],
     "classification": "UNDEFINED",
     "evidence": [],
     "note": "DM9: no scheduler/schedule token in authority inputs (A6 undefined)."},
]

def main():
    # verbatim re-audit of cited evidence lines
    for s in SUBJECTS:
        for f, ln in s["evidence"]:
            line = sheet_lines(f)[ln - 1].strip()
            assert line, f"empty cited line {f}:{ln}"
            s.setdefault("verbatim", []).append({"file": f, "line": ln, "text": line})
    for s in SUBJECTS:
        if s["subject"] == "Kernel":
            assert any("唯一の権限主体" in v["text"] for v in s["verbatim"]), "Kernel root clause mismatch"
        if s["subject"].startswith("Governance Policy adoption"):
            assert any("権限を持つ主体" in v["text"] for v in s["verbatim"]), "adoption requirement mismatch"

    # mechanical counts (evidence-only, no inference)
    ratif_hits = count_token("ratif") + count_token("RATIF") + count_token("ratified")
    draft_version_hits = count_token("0.1.0-draft")
    not_authorized_hits = count_token("Normative adoption: NOT AUTHORIZED")
    assert ratif_hits == 0, "unexpected ratification token"
    assert draft_version_hits > 0 and not_authorized_hits > 0

    dm9 = json.load(open(EXP / "results" / "dm9" / "authority_model.json"))
    dm14 = json.load(open(RESULTS / "closure_prerequisites.json"))

    cls = {}
    for s in SUBJECTS:
        cls[s["classification"]] = cls.get(s["classification"], 0) + 1

    matrix = {"task": "DM18_CONSTITUTION_RATIFICATION_ANALYSIS",
              "subject_count": len(SUBJECTS),
              "classification_counts": cls,
              "corpus_counts": {"ratification_tokens": ratif_hits,
                                "draft_version_fields": draft_version_hits,
                                "normative_adoption_not_authorized_lines": not_authorized_hits},
              "dm9_metrics": dm9["metrics"],
              "subjects": SUBJECTS}
    (RESULTS / "ratification_matrix.json").write_text(
        json.dumps(matrix, ensure_ascii=False, indent=2), encoding="utf-8")

    chain = {"task": "DM18", "chain": [
        {"link": "P1/P9 Canonical History finalization", "authority": "Kernel (AUT-033)",
         "status": "DEFINED", "evidence": "ADL-INV-01 唯一の権限主体; delegation ban 1-74.md:8605"},
        {"link": "Commit ordering guard", "authority": "AUT-035",
         "status": "PARTIALLY_DEFINED", "evidence": "委譲禁止 clause 1-74.md:8605; named holder open (G2)"},
        {"link": "Governance Decision persistence", "authority": "Commit via Kernel",
         "status": "PARTIALLY_DEFINED", "evidence": "45.14-14 unresolved scope; kernel-side commit boundary defined"},
        {"link": "Transition approval authority", "authority": "deferred to adopted Governance Policy",
         "status": "PENDING_ADOPTION", "evidence": "100-124.md:11197 verbatim deferral obligation"},
        {"link": "Policy adoption authority", "authority": "権限を持つ主体 (required)",
         "status": "UNDEFINED", "evidence": "175-199.md:19952 requirement; issuer-subject authority "
                                            "verification question unresolved; no holder named"},
        {"link": "Constitution ratification authority", "authority": "(none)",
         "status": "ABSENT", "evidence": "ratification tokens 0 hits; adoption lines marked NOT AUTHORIZED; "
                                          "LSR-OPEN-20 open"},
    ], "break_point": "Policy adoption authority holder — the chain terminates here; every downstream "
                      "authority (transition approval, exception, emergency, ratification) inherits from it."}
    (RESULTS / "constitutional_authority_chain.json").write_text(
        json.dumps(chain, ensure_ascii=False, indent=2), encoding="utf-8")

    prev = 0.5 * 0.500 + 0.5 * 0.750  # DM14A declared rubric; unchanged by evidence-only analysis
    md = []
    md.append("# DM18 Constitution Ratification Analysis (evidence only)")
    md.append("")
    md.append("## PART 1 — Ratification subjects")
    md.append(f"{len(SUBJECTS)} subjects linked to adoption/approval/ratification/authoritative "
              "acceptance/constitutional acceptance; full list with verbatim evidence in ratification_matrix.json.")
    md.append("")
    md.append("| subject | linked to | classification |")
    md.append("|---|---|---|")
    for s in SUBJECTS:
        md.append(f"| {s['subject']} | {s['linked_to'][0]} | {s['classification']} |")
    md.append("")
    md.append("## PART 2 — Authority sufficiency")
    md.append(f"- DEFINED: {cls.get('DEFINED',0)} (Kernel — sole Canonical Commit authority; the corpus never links it to normative adoption)")
    md.append(f"- PARTIALLY_DEFINED: {cls.get('PARTIALLY_DEFINED',0)} (roles with requirements but no named holder, or authority deferred by verbatim clauses)")
    md.append(f"- UNDEFINED: {cls.get('UNDEFINED',0)} (adoption authority holder, constitution ratification subject, Reviewer, Scheduler)")
    md.append("")
    md.append("## PART 3 — Governance Policy v1.0 adoption today: CONDITIONAL")
    md.append("Adoption machinery exists (STEP-100 AdoptionExecutionPlan/AdoptionAuthorizationRecord/"
              "AdoptionCommitRecord; Contract Adoption requirement 175-199.md:19952; DM17 draft C1-C3), "
              "and the corpus states the authority test ('発行主体が対象の採用行為を実行する権限を持つか'). "
              "But no holder is named and sheets carry 'Normative adoption: NOT AUTHORIZED'. Conditions: "
              "(a) Registry seeding naming an authority-holding subject via existing authority/security "
              "contracts (100-124.md:2875 alignment clause), (b) LSR-OPEN-20 adoption approval conditions closed.")
    md.append("")
    md.append("## PART 4 — Constitution v1.0 ratification today: NO")
    md.append("No ratification subject exists (ratify/ratified tokens: 0 corpus hits). DM14A minimum "
              f"conditions unmet: VERSION draft fields {draft_version_hits} with ratification hits 0 (G5); "
              "STEP-5 numbering gap (G6); G7 obligation clause verbatim still requires "
              "解決条件・責任主体・再照合期限・エスカレーション先 (100-124.md:19818). Even with a named "
              "adoption authority, constitution ratification cannot occur without G7/G6 closure.")
    md.append("")
    md.append("## PART 5 — Minimum blockers (corpus-evidenced)")
    md.append("B1. Adoption authority holder unnamed — requirement 175-199.md:19952 + issuer authority "
              "verification open; 0 named holders; adoption marked NOT AUTHORIZED.")
    md.append("B2. G7 OUTCOME_UNKNOWN resolution semantics (100-124.md:19818 obligation clause).")
    md.append("B3. G6 STEP-5 numbering gap (chapters_index audit record).")
    md.append("B4. Constitution ratification subject absent (0 ratification tokens).")
    md.append("G8 signature/trust-root stays deferred by verbatim clause — not a blocker. G2/G3 optional, G4 intentionally undefined.")
    md.append("")
    md.append("## Final questions")
    md.append("| Q | Answer |")
    md.append("|---|---|")
    md.append("| Q1 who ratifies Governance Policy | No holder defined; corpus requires an authority-holding subject (発行主体 authority verification open). Kernel is the only defined root authority and is not linked to adoption — adoption authority is UNDEFINED pending Registry seeding |")
    md.append("| Q2 who ratifies Constitution | UNDEFINED — no ratification subject exists anywhere in the corpus |")
    md.append("| Q3 Governance Policy v1.0 adoptable now | CONDITIONAL (B1 + LSR-OPEN-20) |")
    md.append("| Q4 Constitution v1.0 ratifiable now | NO (B1+B2+B3+B4) |")
    md.append("| Q5 final constitutional blocker | the single unnamed adoption/ratification authority holder — the authority chain terminates at 権限を持つ主体 |")
    md.append(f"| Q6 justified completeness score | {prev:.1%} — evidence-only: G1 remains open because the adoption event cannot occur today; DM17's 68.75% is a conditional projection, not a counted closure |")
    md.append("")
    md.append("## Final constitutional verdict")
    md.append("The corpus contains a complete authority ROOT (Kernel, P1/P9) and complete procedural "
              "machinery (adoption records, gates, prohibitions), but NO authority holder for normative "
              "adoption or ratification. Ratification of either document is impossible today without new "
              "authority concepts — which the task forbids. The constitution is structurally sound and "
              "operationally unratifiable.")
    (RESULTS / "constitution_ratification_analysis.md").write_text("\n".join(md), encoding="utf-8")

    print(json.dumps({
        "subject_count": len(SUBJECTS),
        "classification_counts": cls,
        "ratification_tokens": ratif_hits,
        "governance_policy_adoption": "CONDITIONAL",
        "constitution_ratification": "NO",
        "final_blocker": "unnamed adoption/ratification authority holder (chain break point)",
        "justified_completeness": prev,
        "verdict": "root authority defined; adoption authority holder absent; unratifiable without new concepts",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
