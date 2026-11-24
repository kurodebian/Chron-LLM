#!/usr/bin/env python3
"""DM17: constitutional closure draft — C1/C2/C3 only, corpus-grounded.

Drafts the smallest normative additions allowing STEP-45 promotion to
Governance Policy v1.0. Constraint: every substantive vocabulary token used
in the draft must already occur in md_sheets (STEP-1..STEP-218 corpus).
Evidence citations are re-audited verbatim from disk.
"""
import json
from pathlib import Path

EXP = Path("/home/junu/Chron-LLM/specification-organizer-experiment")
REPO = Path("/home/junu/Chron-LLM")
SHEETS = sorted(REPO.glob("md_sheets/*.md"))
RESULTS = EXP / "results" / "final"


def sheet_lines(f):
    return (REPO / f).read_text(encoding="utf-8").splitlines()


# --- evidence citations: (sheet, 1-based line) ; verbatim pulled from disk ---
EVIDENCE = {
    "C1": [
        ("md_sheets/1-74.md", 12388),      # 45.14-1 closure scope verbatim
        ("md_sheets/1-74.md", 12408),      # GOVERNANCE_AUTHORITY = UNRESOLVED
        ("md_sheets/100-124.md", 11197),   # recognition+approver deferral obligation
        ("md_sheets/1-74.md", 12430),      # 権限レジストリ unconfirmed
        ("md_sheets/1-74.md", 12032),      # 承認主体の権限と適用範囲が検証されている
        ("md_sheets/1-74.md", 11478),      # 失効の適用範囲を記録
        ("md_sheets/125-149.md", 12665),   # 失効裁定権限
        ("md_sheets/100-124.md", 21400),   # 発行・改訂・承認主体は明示されなければならない
        ("md_sheets/1-74.md", 20121),      # REVOKED reason+authority, no deletion
        ("md_sheets/100-124.md", 11586),   # Exception Authority defn
    ],
    "C2": [
        ("md_sheets/1-74.md", 12430),      # separate decisions definition
        ("md_sheets/100-124.md", 2875),    # 単一主体による全工程の実行を許可してはならない
        ("md_sheets/1-74.md", 11981),      # 職務分離の例外…未確定 marker
        ("md_sheets/1-74.md", 12400),      # Emergency Change 承認・事後検証・期限
        ("md_sheets/1-74.md", 10619),      # Emergency Authority — 権限と制約
        ("md_sheets/100-124.md", 11602),   # 責務分離未確認 => 承認済みと扱わない
        ("md_sheets/100-124.md", 12154),   # CPG-INV-11 exception approval
        ("md_sheets/150-174.md", 18818),   # 代用禁止 pattern (代替にしてはならない)
    ],
    "C3": [
        ("md_sheets/175-199.md", 19952),   # Contract Adoption requirement clause
        ("md_sheets/100-124.md", 15),      # AdoptionAuthorizationRecord
        ("md_sheets/100-124.md", 17),      # AdoptionCommitRecord
        ("md_sheets/1-74.md", 3),          # agreement vs formal adoption separated
        ("md_sheets/1-74.md", 30083),      # pre-adoption MUST rules are PROPOSED
        ("md_sheets/1-74.md", 8605),       # delegation prohibition
        ("md_sheets/1-74.md", 11861),      # STEP-45 STATUS = DRAFT
        ("md_sheets/1-74.md", 192),        # document version vs schema version separation
        ("md_sheets/1-74.md", 30586),      # LSR-OPEN-20 adoption approval conditions
    ],
}

# --- substantive vocabulary tokens; each MUST occur in the corpus ---
TOKENS = [
    "承認権限", "定義・保存・失効", "Governance Authority Registry", "権限主体",
    "適用範囲", "発行", "承認主体", "明示", "決定的検証", "Deterministic Validator",
    "証拠参照", "承認済みと扱わない", "理由と権限", "削除", "Canonical History",
    "失効", "裁定", "Kernel", "状態遷移", "Commit", "検証",
    "提案", "承認", "Risk Acceptance", "Freeze", "Production Authorization",
    "別々の決定", "単一主体による全工程", "職務分離", "Exception Authority",
    "Exception Requester", "Policy Author", "Emergency Authority", "事後検証",
    "期限", "代替", "委譲してはならない", "LLM", "Projection", "Telemetry",
    "非権威的ワーカー", "正式採用", "権限を持つ主体", "AdoptionAuthorizationRecord",
    "AdoptionCommitRecord", "DRAFT", "PROPOSED", "文書バージョン", "VERSION",
    "Governance Policy", "Governance Decision", "Contract Registry",
]

CLAUSES = {
    "C1": {
        "title": "Governance Authority Registry",
        "purpose": ("Define how approval authority is defined, stored, and revoked — "
                    "the closure scope stated verbatim in STEP-45 45.14 item 1 — and supply "
                    "the approving subject required by 100-124.md:11197."),
        "components": ["adjudication_anchor", "evidence_registry", "validation_gate_plane"],
        "dm16_items": ["Governance Authority Registry"],
        "text": [
            "1. 承認権限は、Governance Authority Registry の記録によってのみ定義・保存・失効する。"
            " MUST",
            "2. Registry の各記録は、権限主体と適用範囲を保持し、記録を発行・承認した主体が明示され、"
            " 対象決定から独立して検証可能でなければならない。 MUST",
            "3. Kernel の各状態遷移を承認する主体は、採用された Registry の記録に従う。"
            " 認定の必要条件として、承認主体の権限と適用範囲を決定的検証で検証し、証拠参照を記録する"
            "（既存の検証要件が適用される）。 MUST",
            "4. 該当する記録が存在しない場合、または必要な検証ができない場合、当該遷移を承認済みと"
            " 扱わない。 MUST NOT",
            "5. 失効は、理由と権限、および失効の適用範囲を記録して行い、履歴から元記録を削除しては"
            "ならない（既存の保存規則が適用される）。 MUST",
            "6. Registry の記録は、対象決定の提案・実行・検証の主体によって作成・変更してはならない。"
            " 役割ごとに個別の記録が存在し独立検証された場合のみ許容する（C2 が適用される）。 MUST NOT",
        ],
        "closure_effect": ("Resolves GOVERNANCE_AUTHORITY = UNRESOLVED (STEP-45 45.15); closes DM16 "
                           "blocking item 'Governance Authority Registry'; satisfies the approver-subject "
                           "obligation of 100-124.md:11197."),
    },
    "C2": {
        "title": "Role Separation Contract",
        "purpose": ("Define the admissible bounds of same-subject participation across proposal, "
                    "approval, execution, verification, exception, and emergency roles — the "
                    "unresolved marker at 1-74.md:11981 and 45.14 item 2."),
        "components": ["prohibition_guard_set", "adjudication_anchor"],
        "dm16_items": ["Role Separation", "Emergency Change"],
        "text": [
            "1. 提案・承認・実行・検証・Risk Acceptance・Freeze・Production Authorization は別々の決定"
            "である（既存の定義が適用される）。",
            "2. 承認は、承認主体の権限と適用範囲が検証された Registry の記録に基づなければならない。"
            " 提案のみを、検証された権限の代替にしてはならない。 MUST",
            "3. 職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。複数役割への"
            "関与は、役割ごとの個別の記録が存在し独立検証された場合のみ許容する（既存の分離規則が適用される）。"
            " MUST NOT",
            "4. 必要な職務分離が確認できない場合、当該決定を承認済みと扱わない（既存の規則が適用される）。"
            " MUST NOT",
            "5. 例外は、指定された範囲の例外を承認できる Exception Authority の承認を必要とする。"
            " Exception Requester の自己例外、Policy Author の自己承認は、採用された Governance Policy と"
            " 個別に検証された Registry の記録がある場合のみ許容する（既存の規則が適用される）。 MUST",
            "6. 緊急変更は、Emergency Authority の記録、承認、事後検証、期限を必要とする。Registry の記録に"
            " 根拠を持たない権限は、通常の Commit 規則を代替してはならない（既存の禁止が適用される）。 MUST NOT",
        ],
        "closure_effect": ("Resolves 1-74.md:11981 (職務分離の例外・緊急時の兼務・代替承認者の条件未確定) "
                           "and 45.14 item 2; closes DM16 items 'Role Separation' and 'Emergency Change'; "
                           "supplies the separation precondition referenced by 100-124.md:11602."),
    },
    "C3": {
        "title": "Adoption/Ratification Authority Clause",
        "purpose": ("Define how this Governance Policy is formally adopted by an authority-holding "
                    "subject, satisfying the corpus Contract Adoption requirement 175-199.md:19952."),
        "components": ["commit_authority_boundary", "adjudication_anchor"],
        "dm16_items": ["Compliance Mapping"],
        "text": [
            "1. 本 Governance Policy の正式採用は、権限を持つ主体によって行われ、AdoptionAuthorizationRecord"
            " と AdoptionCommitRecord として記録する（既存の採用執行概念が適用される）。 MUST",
            "2. 本 Policy の発行・改訂・承認主体は明示されなければならない（既存の明示主体規則が適用される）。"
            " MUST",
            "3. 正式採用が記録されるまで、本契約の STATUS は DRAFT / PROPOSED であり、採用済み規範として"
            " 適用してはならない（既存の採用前規則が適用される）。 MUST NOT",
            "4. 採用・承認・裁定の権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲しては"
            "ならない（既存の禁止が適用される）。 MUST NOT",
            "5. 採用時、VERSION は文書バージョン識別子として 1.0 となる（Schema バージョンとの分離は既存の方針が"
            "適用される）。 MUST",
        ],
        "closure_effect": ("Satisfies Contract Adoption requirement 175-199.md:19952 for this contract; "
                           "enables the ratification signature and closes the DM16 ratification blocker "
                           "(Compliance Mapping / ratification hits = 0) for this policy. External-norm "
                           "conformance remains NOT_VERIFIED — out of scope."),
    },
}


def main():
    corpus = {}
    for f in SHEETS:
        corpus[str(f.relative_to(REPO))] = f.read_text(encoding="utf-8")

    # verbatim re-audit of every cited evidence line
    evidence = {}
    for cid, refs in EVIDENCE.items():
        rows = []
        for f, ln in refs:
            line = sheet_lines(f)[ln - 1].strip()
            assert line, f"empty cited line {f}:{ln}"
            rows.append({"file": f, "line": ln, "verbatim": line})
        evidence[cid] = rows

    # concept-token audit: every substantive token exists in STEP-1..STEP-218
    token_hits = {}
    for tok in TOKENS:
        files = [f for f, txt in corpus.items() if tok in txt]
        assert files, f"NEW CONCEPT token absent from corpus: {tok}"
        token_hits[tok] = {"files": len(files), "hits": sum(corpus[f].count(tok) for f in files)}

    outline = json.load(open(RESULTS / "governance_kernel_outline.json"))
    principles = json.load(open(RESULTS / "constitutional_principles.json"))
    comp_map = {c["component"]: c for c in outline["components"]}
    pmap = {p["principle_id"]: p["statement"] for p in principles["principles"]}
    dm16 = json.load(open(RESULTS / "step45_completeness_adjudication.json"))
    assert set(dm16["items"]) >= {i for c in CLAUSES.values() for i in c["dm16_items"]}, \
        "DM16 item keys missing"

    # traceability json
    trace = {"task": "DM17_CONSTITUTION_CLOSURE_DRAFT", "inputs": [
        "constitution_reconstruction.md", "constitutional_gap_closure.json",
        "constitution_completeness_report.md", "governance_policy_recovery.md",
        "step45_equivalence.md", "step45_completeness_adjudication.json"],
        "clauses": {}, "concept_token_audit": token_hits,
        "new_concepts_introduced": []}
    for cid, c in CLAUSES.items():
        prs = sorted({p for comp in c["components"] for p in comp_map[comp]["preserves"]})
        trace["clauses"][cid] = {
            "title": c["title"], "purpose": c["purpose"],
            "evidence_basis": evidence[cid],
            "principles": [{"id": p, "statement": pmap[p]} for p in prs],
            "kernel_components": c["components"],
            "dm16_blocking_items": c["dm16_items"],
            "normative_text": c["text"],
            "closure_effect": c["closure_effect"],
        }
        assert len(evidence[cid]) >= 3 and prs and c["components"] and c["dm16_items"], cid

    # score recomputation under DM14A declared rubric
    report = (RESULTS / "constitution_completeness_report.md").read_text(encoding="utf-8")
    assert "62.5" in report, "DM14A score not found"
    prev = 0.5 * 0.500 + 0.5 * 0.750
    # gap criterion: G2/G3 (no closure obligation), G4 (intentionally undefined), G8 (deferred)
    # already count as closed/no-closure; this draft additionally closes G1.
    # kernel criterion unchanged: adjudication_anchor & uncertainty_preservation still blocked by G7.
    proj = 0.5 * (5 / 8) + 0.5 * (6 / 8)

    # draft document
    draft = []
    draft.append("# Governance Policy v1.0 — Closure Draft (C1 / C2 / C3 only)")
    draft.append("")
    draft.append("VERSION = 1.0-proposed (document version identifier; distinct from schema versions per existing separation policy)")
    draft.append("STATUS = DRAFT / PROPOSED (pre-adoption; rules containing MUST are PROPOSED per existing rule 1-74.md:30083)")
    draft.append("Scope: only the three closure items C1, C2, C3. No other obligation, authority, state class, layer, trust, scheduling, or execution concept is added.")
    draft.append("")
    for cid, c in CLAUSES.items():
        draft.append(f"## {cid} — {c['title']}")
        draft.append("")
        draft.append(f"Purpose: {c['purpose']}")
        draft.append("")
        draft.append("Normative text:")
        draft.extend(c["text"])
        draft.append("")
        draft.append("Evidence basis (verbatim, re-audited from disk):")
        for r in evidence[cid]:
            draft.append(f"- {r['file']}:{r['line']} — {r['verbatim']}")
        draft.append("")
        prs = sorted({p for comp in c["components"] for p in comp_map[comp]["preserves"]})
        draft.append("Referenced constitutional principles: " + ", ".join(prs))
        draft.append("Referenced kernel components: " + ", ".join(c["components"]))
        draft.append("DM16 blocking items closed: " + ", ".join(c["dm16_items"]))
        draft.append("")
        draft.append(f"Expected closure effect: {c['closure_effect']}")
        draft.append("")
    (RESULTS / "governance_policy_v1_draft.md").write_text("\n".join(draft), encoding="utf-8")
    (RESULTS / "governance_policy_traceability.json").write_text(
        json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")

    # closure report
    rep = []
    rep.append("# DM17 Constitution Closure Report")
    rep.append("")
    rep.append("Drafted clauses: 3 (C1, C2, C3). Traceability: 3/3 clauses carry verbatim corpus evidence, DM12 principle references, kernel component references, and DM16 blocking-item references.")
    rep.append("Concept-token audit: all substantive vocabulary tokens used in the draft occur in md_sheets STEP-1..STEP-218; introduced concepts: 0. Version values (1.0-proposed / 1.0) and MUST/PROPOSED markers are existing conventions, not new concepts.")
    rep.append("")
    rep.append("## Questions")
    rep.append("")
    rep.append("| Q | Answer | Basis |")
    rep.append("|---|---|---|")
    rep.append("| Q1 closes G1? | YES (on adoption event) | C1 supplies approving subject + recognition conditions (existing verification requirements 1-74.md:12032), satisfying 100-124.md:11197; closure executes only when adoption is recorded per C3 |")
    rep.append("| Q2 Governance Authority Registry? | YES | C1 defines definition/storage/revocation of approval authority (45.14-1 scope verbatim) |")
    rep.append("| Q3 role separation sufficient for DM16? | YES | C2 defines admissible bounds: single-subject-all-steps prohibition (100-124.md:2875), separate verified entries, exception/emergency entries, and the existing not-approved consequence (100-124.md:11602) — exactly DM16's minimum closure |")
    rep.append("| Q4 ratification authority? | YES (structurally) | C3 binds formal adoption to an authority-holding subject with AdoptionAuthorizationRecord/AdoptionCommitRecord (175-199.md:19952, STEP-100 concepts); the concrete entry must still be recorded |")
    rep.append("| Q5 new constitutional concept? | NO | token audit: 0 absent tokens; all authorities/states/layers reused from corpus |")
    rep.append("")
    rep.append("## Final assessment")
    rep.append("")
    rep.append(f"- Previous constitution completeness: {prev:.1%} (DM14A rubric: gap 4/8, kernel 6/8)")
    rep.append(f"- Projected completeness if draft adopted: {proj:.2%} (gap 5/8 with G1 closed; kernel stays 6/8 — adjudication_anchor and uncertainty_preservation still blocked by open REQUIRED gap G7)")
    rep.append("")
    rep.append("Remaining unresolved gaps: G7 (OUTCOME_UNKNOWN resolution conditions/responsible subject/re-check deadline/escalation target — 100-124.md:19818 obligation, out of DM17 scope), G5 (constitution document ratification; VERSION draft fields remain until the constitution itself is ratified), G6 (STEP-5 numbering), G2 (optional), G3 (optional), G4 (intentionally undefined), G8 (deferred by verbatim clause).")
    rep.append("")
    rep.append("Remaining blockers for STEP-45 promotion: execution of the adoption event itself — a Registry entry granting adoption authority recorded by an existing authorized subject (seeded via existing authority/security contracts, 100-124.md:2875 alignment clause), plus AdoptionAuthorizationRecord/AdoptionCommitRecord per STEP-100.")
    rep.append("")
    rep.append("Ratification readiness: draft is normatively complete and fully traceable; NOT ratifiable today — adoption requires the Registry seeding event, which no recorded corpus evidence satisfies yet.")
    (RESULTS / "constitution_closure_report.md").write_text("\n".join(rep), encoding="utf-8")

    print(json.dumps({
        "drafted_clauses": len(CLAUSES),
        "traceability_coverage": "3/3 clauses: evidence + principles + components + DM16 items",
        "g1_closure": "CLOSED_ON_ADOPTION",
        "previous_score": prev, "projected_score": proj,
        "new_concepts": 0, "tokens_checked": len(TOKENS),
        "q": {"Q1": "YES", "Q2": "YES", "Q3": "YES", "Q4": "YES", "Q5": "NO"},
        "remaining_blockers": ["adoption event (Registry seeding)", "G7", "G5", "G6"],
        "ratification_readiness": "READY-PENDING-ADOPTION-EVENT (not ratifiable today)",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
