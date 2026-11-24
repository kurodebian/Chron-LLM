#!/usr/bin/env python3
"""DM20: Constitution Acceptance Record — recording phase only.

Compiles final adjudications from DM12..DM19 artifacts into one acceptance
record. No discovery, no inference, no creation of new normative content:
every section is transcribed or programmatically parsed from existing
artifacts, with verbatim citations re-audited against md_sheets.
"""
import json
import re
from pathlib import Path

EXP = Path("/home/junu/Chron-LLM/specification-organizer-experiment")
REPO = Path("/home/junu/Chron-LLM")
RESULTS = EXP / "results" / "final"


def sheet_lines(f):
    return (REPO / f).read_text(encoding="utf-8").splitlines()


VERBATIM = {
    "root_authority": ("md_sheets/1-74.md", 25600, "正規履歴への Commit の唯一の権限主体"),
    "delegation_ban": ("md_sheets/1-74.md", 8605, "委譲"),
    "g7_obligation": ("md_sheets/100-124.md", 19818, "OUTCOME_UNKNOWN"),
    "g1_deferral": ("md_sheets/100-124.md", 11197, "別途採用された Governance Policy"),
    "policy_author_deferral": ("md_sheets/100-124.md", 11602, "別途採用された"),
    "adoption_requirement": ("md_sheets/175-199.md", 19952, "権限を持つ主体"),
    "adoption_open_question": ("md_sheets/175-199.md", 20513, "採用行為を実行する権限"),
    "runtime_values_deferral": ("md_sheets/200-218.md", 9990, "別途採用された規範契約"),
    "emergency_external_condition": ("md_sheets/200-218.md", 15059, "別の採用済み契約"),
    "adoption_conditions_open": ("md_sheets/1-74.md", 30586, "LSR-OPEN-20"),
    "alignment_pending": ("md_sheets/1-74.md", 29714, "整合性が確認されるまでは正式"),
    "anti_bootstrap": ("md_sheets/175-199.md", 19837, "Bootstrap だけを根拠"),
    "anti_self_adoption": ("md_sheets/100-124.md", 12239, "確定・採用済みとは扱わない"),
    "kernel_commit_only": ("md_sheets/100-124.md", 114, "Kernel のみが実施する"),
}


def main():
    vb = {}
    for k, (f, ln, needle) in VERBATIM.items():
        line = sheet_lines(f)[ln - 1].strip()
        assert needle in line, f"verbatim mismatch {k}: {f}:{ln} — {line[:80]!r}"
        vb[k] = {"file": f, "line": ln, "text": line}

    principles = json.load(open(RESULTS / "constitutional_principles.json"))
    kernel = json.load(open(RESULTS / "governance_kernel_outline.json"))
    recon = (RESULTS / "constitution_reconstruction.md").read_text(encoding="utf-8")
    layers = re.findall(r"### ([^—]+) — (\d+) artifact hits", recon)
    completeness_md = (RESULTS / "constitution_completeness_report.md").read_text(encoding="utf-8")
    gap_rows = [ln for ln in completeness_md.splitlines() if re.match(r"^\| G\d ", ln)]
    matrix = json.load(open(RESULTS / "ratification_matrix.json"))
    bootstrap = json.load(open(RESULTS / "constitutional_bootstrap_analysis.json"))
    draft_status = "STATUS = DRAFT (PROPOSED) — closure takes effect only on adoption event (DM17)"

    assert principles["principle_count"] == len(principles["principles"]) == 9
    assert len(kernel["components"]) == 8
    assert len(layers) == 18
    assert len(gap_rows) == 8

    md = ["# Constitution Acceptance Record — Chron-LLM (DM20)", "",
          "Recording phase only: all content below is transcribed or parsed from DM12..DM19 artifacts.",
          "Verbatim citations re-audited against md_sheets at generation time.", ""]

    md.append("## Constitutional principles (DM12, 9)")
    for p in principles["principles"]:
        md.append(f"- {p['principle_id']}: {p['statement']}")
    md.append("")
    md.append("Final constitutional statement (DM12, verbatim):")
    md.append(f"> {principles['final_constitutional_statement']}")
    md.append("")

    md.append("## Constitutional layers (DM12, 18)")
    for name, hits in layers:
        md.append(f"- {name.strip()} — {hits} artifact hits")
    md.append("")

    md.append("## Governance kernel (DM12, 8 boundaries)")
    for c in kernel["components"]:
        md.append(f"- {c['component']}")
    md.append(f"Kernel note (verbatim): {kernel['kernel_note']}")
    md.append("")

    md.append("## Root authority")
    md.append(f"- {vb['root_authority']['file']}:{vb['root_authority']['line']} — {vb['root_authority']['text']}")
    md.append(f"- Non-delegable: {vb['delegation_ban']['file']}:{vb['delegation_ban']['line']} — {vb['delegation_ban']['text']}")
    md.append("- Kernel finalizes only via Commit Protocol: " +
              f"{vb['kernel_commit_only']['file']}:{vb['kernel_commit_only']['line']}")
    md.append("- Kernel is the only DEFINED authority subject (DM18 matrix: DEFINED=1, PARTIALLY_DEFINED=11, UNDEFINED=4).")
    md.append("")

    md.append("## External authority boundary (DM19 adjudication)")
    md.append(f"- Primary classification: {bootstrap['classification']['primary']}")
    bd = bootstrap["counts"]
    md.append(f"- Corpus presupposes adopted norms as external inputs: 別途採用された x{bd['別途採用された']}, 採用済み x{bd['採用済み']}")
    md.append("- Authority is verified (Authority Validator), never granted by the system.")
    md.append("- Internal authority-of-authorities deliberately forbidden:")
    md.append(f"  - anti-Bootstrap: {vb['anti_bootstrap']['file']}:{vb['anti_bootstrap']['line']}")
    md.append(f"  - anti-self-adoption: {vb['anti_self_adoption']['file']}:{vb['anti_self_adoption']['line']}")
    md.append("- Adoption authority holder: UNDEFINED (DM18).")
    md.append("")

    md.append("## Completion status")
    md.append("- Constitution v1.0: NOT RATIFIED (DM18 — ratification subject absent, ratification tokens 0 corpus hits)")
    md.append(f"- Governance Policy v1.0: {draft_status} — adoption CONDITIONAL (DM18 PART 3)")
    md.append("- Constitution completeness: 62.5% justified (DM14A rubric, reaffirmed by DM18 evidence-only rule);")
    md.append("  68.75% is a conditional projection contingent on an adoption event that cannot occur today (DM17).")
    md.append("- Gap ledger (DM14A, parsed verbatim):")
    for row in gap_rows:
        md.append(f"  {row}")
    md.append("")

    md.append("## Open obligations (corpus-evidenced)")
    md.append(f"- O1 G7: {vb['g7_obligation']['file']}:{vb['g7_obligation']['line']} — {vb['g7_obligation']['text']}")
    md.append(f"- O2 G1: {vb['g1_deferral']['file']}:{vb['g1_deferral']['line']} — {vb['g1_deferral']['text']}")
    md.append(f"- O3 adoption authority holder required: {vb['adoption_requirement']['file']}:{vb['adoption_requirement']['line']}")
    md.append(f"- O4 adoption authority open question: {vb['adoption_open_question']['file']}:{vb['adoption_open_question']['line']}")
    md.append(f"- O5 adoption approval conditions OPEN: {vb['adoption_conditions_open']['file']}:{vb['adoption_conditions_open']['line']}")
    md.append(f"- O6 formalization pending Kernel-contract alignment: {vb['alignment_pending']['file']}:{vb['alignment_pending']['line']}")
    md.append("- O7 G6 STEP-5 numbering gap (chapters_index audit record, DM14A ledger above)")
    md.append("- O8 G5 VERSION fields draft-only until ratification (DM14A ledger above)")
    md.append("")

    md.append("## Explicitly external responsibilities (verbatim deferral clauses)")
    md.append(f"- Transition approval + recognition conditions: {vb['g1_deferral']['file']}:{vb['g1_deferral']['line']}")
    md.append(f"- Policy Author / Exception Requester approval powers: {vb['policy_author_deferral']['file']}:{vb['policy_author_deferral']['line']}")
    md.append(f"- Concrete runtime values / operational authority: {vb['runtime_values_deferral']['file']}:{vb['runtime_values_deferral']['line']}")
    md.append(f"- Emergency authority scope only via separately adopted contract: {vb['emergency_external_condition']['file']}:{vb['emergency_external_condition']['line']}")
    md.append("- Constitution adoption/ratification authority itself (DM19: external precondition, holder nowhere named)")
    md.append("- Signature/trust root: deferred by verbatim clause (DM14A G8 DEFERRED — not a blocker)")
    md.append("")

    md.append("## Final statement")
    md.append("PROVEN (artifact-backed): the constitutional architecture — 9 principles, 18 layers, 8 kernel boundaries,")
    md.append("Kernel as sole defined root authority (non-delegable); the complete authority chain up to the adoption")
    md.append("authority; the DM17 draft closes G1 normatively on adoption; the authority-of-authorities absence is a")
    md.append("deliberate external boundary (DM19 primary C), not an oversight.")
    md.append("NOT PROVEN: any ratification or adoption event today (no authority holder exists; Q4 of DM18: validity")
    md.append("cannot emerge from currently defined authorities alone); G7 resolution semantics; G6 numbering;")
    md.append("Governance Policy or Constitution v1.0 in force status; identity of any authority holder.")
    md.append("OUTSIDE CONSTITUTIONAL SCOPE: the external adoption act and the origin of its authority; concrete")
    md.append("runtime values and operational limits (200-218.md:9990); signature/trust root (deferred to Trust Policy);")
    md.append("authority assignment and holder selection — the corpus verifies authority, never grants it.")
    md.append("")
    md.append(f"Record verdict: {bootstrap['final_statement']}")

    (RESULTS / "constitution_acceptance_record.md").write_text("\n".join(md), encoding="utf-8")

    print(json.dumps({
        "principles": principles["principle_count"],
        "layers": len(layers),
        "kernel_components": len(kernel["components"]),
        "gap_rows": len(gap_rows),
        "verbatim_citations_audited": len(vb),
        "status": {"constitution_v1": "NOT RATIFIED", "governance_policy_v1": "DRAFT — adoption CONDITIONAL",
                   "completeness_justified": "62.5%", "completeness_projected_conditional": "68.75%"},
        "record": str(RESULTS / "constitution_acceptance_record.md"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
