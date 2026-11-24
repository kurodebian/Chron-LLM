#!/usr/bin/env python3
"""DM5 kernel IR generation from kernel-ready DM4C invariants only.

Filter: enforcement in {runtime_enforced, compile_time_enforceable}; expected 80.
1 invariant = 1 IR node; no node exists without full provenance
(source steps, supporting facts, evidence phrase, evidence hash(es)).

DO_NOT honored: nothing is inferred — the :predicate slot carries ONLY the
DM3 predicate token (authorize / must_not / must / defines) taken verbatim
from the supporting fact; assertion text is verbatim evidence. Executable
predicate bodies are kernel-side obligations recorded as hooks keyed by
invariant id, NOT fabricated semantics.

Node kinds (deterministic mapping):
  ProhibitionFact -> prohibition ; RequirementFact -> requirement ;
  class I8 Validation -> validation-rule ; otherwise -> invariant.

kernel_ir.lisp is pure readable data (one node form per invariant); SBCL
parses it and the parsed form count is embedded in the manifest.

Run from experiment root:  python3 tools/dm5_kernel_ir.py
"""
import json
import subprocess
import sys
from pathlib import Path

EXP = Path(".")
INVENTORY = EXP / "results/dm4c/invariant_inventory.json"
OUT_DIR = EXP / "results/dm5"
EXPECTED = 80


def lisp_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main() -> int:
    inv = json.loads(INVENTORY.read_text())
    facts_by_id = {}
    dm3 = json.loads((EXP / "results/dm3/dm3_fact_inventory.json").read_text())
    for f in dm3["facts"]:
        facts_by_id[f["fact_id"]] = f

    sources = [iv for iv in inv["invariants"]
               if iv["enforcement"] in ("runtime_enforced", "compile_time_enforceable")]
    if len(sources) != EXPECTED:
        sys.exit(f"FATAL: expected {EXPECTED} kernel-ready invariants, found {len(sources)}")

    forms = []
    nodes = []
    for iv in sorted(sources, key=lambda x: x["invariant_id"]):
        rep = facts_by_id[iv["supporting_facts"][0]]
        kind = ("prohibition" if iv["fact_type"] == "ProhibitionFact"
                else "requirement" if iv["fact_type"] == "RequirementFact"
                else "validation-rule" if iv["class"] == "I8 Validation"
                else "invariant")
        hashes = sorted({facts_by_id[fid]["evidence_hash"] for fid in iv["supporting_facts"]})
        slot = lambda name, val: f"  {name} {val}"
        parts = [f"({kind}",
                 slot(":id", lisp_str(iv["invariant_id"])),
                 slot(":class", lisp_str(iv["class"])),
                 slot(":enforcement", iv["enforcement"]),
                 slot(":predicate", rep["predicate"]),          # verbatim DM3 token
                 slot(":assertion", lisp_str(iv["assertion"])),
                 slot(":evidence-phrase", lisp_str(iv["evidence_phrases"][0])),
                 slot(":hook", f'(hook "{iv["invariant_id"]}")')]
        if len(iv["source_steps"]) == 1:
            parts.append(slot(":source-step", lisp_str(iv["source_steps"][0])))
        else:
            parts.append(slot(":source-steps",
                              '(' + ' '.join(lisp_str(s) for s in iv["source_steps"]) + ')'))
        if len(hashes) == 1:
            parts.append(slot(":evidence-hash", lisp_str(hashes[0])))
        else:
            parts.append(slot(":evidence-hashes", '(' + ' '.join(lisp_str(h) for h in hashes) + ')'))
        parts.append(slot(":supporting-facts",
                          '(' + ' '.join(lisp_str(fid) for fid in iv["supporting_facts"]) + ')'))
        parts.append(')')
        forms.append('\n'.join(parts))
        nodes.append({
            "ir_kind": kind, "invariant_id": iv["invariant_id"], "class": iv["class"],
            "enforcement": iv["enforcement"], "predicate_token": rep["predicate"],
            "assertion": iv["assertion"], "evidence_phrase": iv["evidence_phrases"][0],
            "evidence_hashes": hashes,
            "source_steps": iv["source_steps"],
            "supporting_facts": iv["supporting_facts"],
            "predicate_body": "UNIMPLEMENTED — kernel hook, semantics not inferred",
        })

    header = ("; Chron-OS kernel IR — generated from DM4C kernel-ready invariants\n"
              "; provenance-complete registry; predicates are DM3 tokens + hook slots;\n"
              "; no inferred predicates, actors, states, dependencies or execution order.\n")
    ir_text = header + "\n".join(forms) + "\n"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "kernel_ir.lisp").write_text(ir_text)

    # SBCL parse validation (read forms, do not eval) via a loadable script
    validator = OUT_DIR / "validate_kernel_ir.lisp"
    validator_text = """(defun validate-ir ()
  (let ((stream (open "results/dm5/kernel_ir.lisp" :direction :input)))
    (let ((forms (loop for form = (read stream nil nil) while form collect form)))
      (format t "~&PARSED-FORMS: ~D~%" (length forms))
      (format t "~&KINDS-OK: ~S~%"
        (every (lambda (f)
                (member (car f)
                        (quote (invariant requirement prohibition validation-rule))))
               forms))
      (format t "~&PROVENANCE-OK: ~S~%"
        (every (lambda (f)
                 (and (member (quote :assertion) f)
                      (or (member (quote :evidence-hash) f)
                          (member (quote :evidence-hashes) f))
                      (or (member (quote :source-step) f)
                          (member (quote :source-steps) f))
                      (member (quote :supporting-facts) f)))
               forms)))))
(validate-ir)
(sb-ext:quit :unix-status 0)
"""
    assert validator_text.count("(") == validator_text.count(")"), "validator paren imbalance"
    validator.write_text(validator_text)
    sbcl_result = None
    try:
        proc = subprocess.run(
            ["sbcl", "--non-interactive", "--load", str(validator)],
            capture_output=True, text=True, timeout=120,
            env={"XDG_CACHE_HOME": "/tmp", "HOME": str(Path.home()), "PATH": "/usr/bin:/usr/local/bin:/bin"})
        if proc.returncode == 0:
            sbcl_result = proc.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    if sbcl_result is None:
        sys.exit("FATAL: SBCL validation could not run — IR must be verified before manifest write")

    parsed = int(sbcl_result.split("PARSED-FORMS: ")[1].split()[0])
    kinds_ok = "KINDS-OK: T" in sbcl_result
    prov_ok = "PROVENANCE-OK: T" in sbcl_result
    if parsed != len(sources) or not kinds_ok or not prov_ok:
        sys.exit(f"FATAL: SBCL validation failed: parsed={parsed} kinds_ok={kinds_ok} prov_ok={prov_ok}")

    runtime_rules = sum(1 for n in nodes if n["enforcement"] == "runtime_enforced")
    compile_rules = sum(1 for n in nodes if n["enforcement"] == "compile_time_enforceable")
    unmapped = len(sources) - len(nodes)

    manifest = {
        "schema_version": "chron-llm/dm5-kernel-ir-manifest/1",
        "generated_at": "2026-11-23",
        "input": "results/dm4c/invariant_inventory.json",
        "filter": "enforcement in {runtime_enforced, compile_time_enforceable}",
        "source_invariant_count": len(sources),
        "expected_source_count": EXPECTED,
        "ir_file": "results/dm5/kernel_ir.lisp",
        "sbcl_validation": {"parsed_forms": parsed, "kinds_ok": kinds_ok,
                            "provenance_ok": prov_ok, "raw": sbcl_result},
        "nodes": nodes,
        "metrics": {
            "ir_nodes": len(nodes),
            "runtime_rules": runtime_rules,
            "compile_time_rules": compile_rules,
            "unmapped_invariants": unmapped,
            "kind_counts": {k: sum(1 for n in nodes if n["ir_kind"] == k)
                            for k in ("invariant", "requirement", "prohibition", "validation-rule")},
            "verification": "ir_count == source_invariant_count",
            "termination": "all 80 kernel-ready invariants processed",
        },
        "forbidden_constraints_honored": {
            "infer_dependencies": False, "infer_actors": False, "infer_states": False,
            "infer_execution_order": False, "infer_missing_predicates": False,
        },
    }
    (OUT_DIR / "kernel_ir_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    kind_counts = manifest["metrics"]["kind_counts"]
    report = f"""# DM5 Kernel IR Generation Report

Date: 2026-11-23 | Deterministic generation; no inference.

## Input / Filter
results/dm4c/invariant_inventory.json, enforcement filter runtime_enforced +
compile_time_enforceable. Source count {len(sources)} == expected 80.

## IR
results/dm5/kernel_ir.lisp — pure readable CL data, one node form per invariant:
`(invariant|requirement|prohibition|validation-rule :id :class :enforcement
:predicate :assertion :evidence-phrase :hook :source-step(s)
:evidence-hash(es) :supporting-facts)`.

Node kind mapping: ProhibitionFact -> prohibition ({kind_counts['prohibition']}),
RequirementFact -> requirement ({kind_counts['requirement']}),
class I8 Validation -> validation-rule ({kind_counts['validation-rule']}),
Authorization/Definition -> invariant ({kind_counts['invariant']}).

## Provenance constraint
Every node carries source step(s), supporting fact(s), verbatim evidence phrase
and evidence hash(es). No node exists without provenance — SBCL validated:
{sbcl_result.replace(chr(10), ' | ')}

## Predicate policy
:predicate holds ONLY the verbatim DM3 predicate token; :hook declares a kernel
implementation slot per invariant id. Predicate bodies are NOT fabricated
(DO_NOT: infer missing predicates). 80 hooks await kernel-side implementation.

## Metrics
| metric | value |
|---|---|
| ir_nodes | {len(nodes)} |
| runtime_rules | {runtime_rules} |
| compile_time_rules | {compile_rules} |
| unmapped_invariants | {unmapped} |

VERIFY: ir_count ({len(nodes)}) == source_invariant_count ({len(sources)}) — enforced
in-script before manifest write. TERMINATION: all 80 kernel-ready invariants processed.

## Remaining blockers before executable kernel
1. 80 predicate bodies unimplemented (hook slots; text->predicate semantics
   needs adjudication, which inference must not supply).
2. No state vocabulary: assertions reference states (ACCEPTANCE_SUSPENDED etc.)
   but the kernel state model is undefined — inferring it is forbidden.
3. No execution order / dependencies among nodes by design; dispatcher policy
   must be authored separately.
4. audit_only (157) and human_review_required (139) DM4C invariants are outside
   kernel IR by filter; they belong to audit and review layers.
"""
    (OUT_DIR / "kernel_ir_report.md").write_text(report)
    print(json.dumps(manifest["metrics"], ensure_ascii=False))
    print("SBCL:", sbcl_result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
