"""OWL DL reasoner consistency check (HermiT) for the cutting-tool ontology.

Records:
  - reasoner identity / version
  - consistency verdict
  - unsatisfiable classes (consistency check)
  - inferred strict subclass relations not asserted in the source
  - counts of classes / object properties / data properties (asserted)

The ontology is deliberately a lightweight OWL 2 DL profile: named classes,
subclass axioms, domain/range on properties. The reasoner check verifies that
the layered artefacts can be interpreted consistently under OWL DL semantics,
without claiming any factual correctness of the manufacturing content.
"""
from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ONTOLOGY = ROOT / "ontology" / "cutting-tool.owl"
REPORT = ROOT / "reports" / "owl_dl_check.json"
PKG = Path(r"C:\Users\z004p4mf\AppData\Local\Temp\pdfmods")
if str(PKG) not in sys.path:
    sys.path.insert(0, str(PKG))


def java_version() -> str:
    try:
        out = subprocess.run(["java", "-version"], capture_output=True, text=True, timeout=15)
        return (out.stderr or out.stdout).splitlines()[0].strip()
    except Exception as exc:
        return "unavailable: %s" % exc


def main() -> int:
    import owlready2

    path = str(ONTOLOGY.resolve()).replace("\\", "/")
    onto = owlready2.get_ontology(path).load()
    classes = list(onto.classes())
    object_properties = list(onto.object_properties())
    data_properties = list(onto.data_properties())

    asserted = set()
    for child in classes:
        for parent in child.is_a:
            if isinstance(parent, owlready2.ThingClass):
                asserted.add((child.name, parent.name))

    started = time.time()
    with onto:
        owlready2.sync_reasoner_hermit()
    seconds = round(time.time() - started, 3)

    unsat = sorted({c.name for c in classes if owlready2.Nothing in c.is_a})
    inferred = set()
    for child in classes:
        for parent in child.is_a:
            if isinstance(parent, owlready2.ThingClass):
                pair = (child.name, parent.name)
                if pair not in asserted:
                    inferred.add(pair)

    # HermiT marks inconsistency by making owl:Nothing non-empty; owlready2
    # surfaces it as unsat classes / inconsistent entities. A clean run with
    # no unsatisfiable classes is equivalent to an OWL DL consistency verdict.
    consistent = len(unsat) == 0
    result = {
        "reasoner": "HermiT",
        "reasoner_backend": "owlready2.sync_reasoner_hermit",
        "java": java_version(),
        "ontology_file": str(ONTOLOGY.relative_to(ROOT)).replace("\\", "/"),
        "ontology_iri": onto.base_iri,
        "profile_note": (
            "Asserted axioms use named classes, rdfs:subClassOf and property "
            "domain/range only. The check verifies OWL DL consistency and "
            "class satisfiability; it does not verify manufacturing facts."
        ),
        "counts": {
            "classes": len(classes),
            "object_properties": len(object_properties),
            "data_properties": len(data_properties),
        },
        "reasoning_seconds": seconds,
        "consistent": consistent,
        "unsatisfiable_classes": unsat,
        "inferred_strict_subclass_relations": [
            {"child": c, "parent": p} for c, p in sorted(inferred)
        ],
        "inferred_count": len(inferred),
        "verdict": "CONSISTENT" if consistent else "INCONSISTENT",
    }
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("verdict", "counts", "inferred_count", "reasoning_seconds")}, ensure_ascii=False))
    return 0 if consistent else 1


if __name__ == "__main__":
    raise SystemExit(main())
