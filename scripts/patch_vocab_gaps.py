"""Gap-driven SKOS vocabulary patch (one-shot, idempotent).

Maps the 16 unresolved Jinlu concept terms and the 24 unresolved vendor-search
terms onto the existing SKOS value space. Two mechanisms are used, and each is
chosen conservatively:

  altLabel  - the term is an observed naming variant of an EXISTING concept;
              no new concept is created (preferred, preserves the taxonomy).
  new       - the term denotes a dimension absent from every scheme (operation
              stage, cutting condition, generic steel/cast iron, CVD/PVD coating
              as a standalone process term); a new skos:Concept is created with
              an explicit broader node and inScheme.

Every insertion is guarded by an assertion so that a second run or a changed
baseline fails loudly instead of silently duplicating triples.

Run: python scripts/patch_vocab_gaps.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VOCAB = ROOT / "vocabulary"
REPORT = ROOT / "reports" / "vocab_gap_patch.json"
PKG = Path(r"C:\Users\z004p4mf\AppData\Local\Temp\pdfmods")
if str(PKG) not in sys.path:
    sys.path.insert(0, str(PKG))

# term -> (scheme_file, action, target local name or new URI, note)
PLAN = {
    # --- process scheme: alias onto existing concepts -----------------------
    "车削": ("process", "alt", "turning", "generic turning label; existing prefLabel is 普通车削加工"),
    "普通车削": ("process", "alt", "turning", "short form of 普通车削加工"),
    "切断": ("process", "alt", "parting", "short form of 切断加工"),
    "切槽": ("process", "alt", "grooving", "short form of 切槽加工"),
    "切断切槽": ("process", "alt", "parting-grooving", "short form of 切断切槽加工"),
    "铣削": ("process", "alt", "milling", "generic milling label; existing prefLabel is 铣削加工"),
    "仿形车削": ("process", "alt", "profiling-turning", "observed variant of 仿形/车削加工"),
    # --- process scheme: genuinely new operation-stage / condition dimensions
    "精加工": ("process", "new", "finishing-operation", "operation stage, orthogonal to process-type branches"),
    "半精加工": ("process", "new", "semi-finishing-operation", "operation stage, orthogonal to process-type branches"),
    "粗加工": ("process", "new", "roughing-operation", "operation stage, orthogonal to process-type branches"),
    "连续": ("process", "new", "continuous-cutting", "cutting condition: continuous cut"),
    "断续": ("process", "new", "interrupted-cutting", "cutting condition: interrupted cut"),
    # --- tool scheme: aliases onto existing concepts ------------------------
    "车削刀具": ("tool", "alt", "general-turning", "short form of 普通车削刀具"),
    "可转位车削刀片": ("tool", "alt", "turning-insert", "catalogue product-line label for a turning insert"),
    "方肩铣刀具": ("tool", "new", "square-shoulder-milling-tool", "tool subtype absent from tool scheme"),
    "面铣刀具": ("tool", "new", "face-milling-tool", "tool subtype absent from tool scheme"),
    "高进给铣削刀具": ("tool", "new", "high-feed-milling-tool", "tool subtype absent from tool scheme"),
    "仿形铣刀具": ("tool", "new", "profile-milling-tool", "tool subtype absent from tool scheme"),
    "槽铣刀具": ("tool", "new", "slot-milling-tool", "tool subtype absent from tool scheme"),
    # --- material scheme: aliases onto existing concepts --------------------
    "铸铁": ("material", "alt", "K", "ISO K group is cast iron; generic label observed in catalogues"),
    "钢": ("material", "alt", "P", "ISO P group is steel; generic label observed in catalogues"),
    "铝": ("material", "alt", "aluminium-alloy", "short form of 铝合金"),
    "CVD涂层": ("material", "alt", "cvd-coated-carbide", "short form of CVD涂层硬质合金"),
    "PVD涂层": ("material", "alt", "pvd-coated-carbide", "short form of PVD涂层硬质合金"),
}

NEW_CONCEPTS = {
    "process": [
        ("finishing-operation", "精加工", "finishing", "top"),
        ("semi-finishing-operation", "半精加工", "semi-finishing", "top"),
        ("roughing-operation", "粗加工", "roughing", "top"),
        ("continuous-cutting", "连续切削", "continuous-cutting", "top"),
        ("interrupted-cutting", "断续切削", "interrupted-cutting", "top"),
    ],
    "tool": [
        ("square-shoulder-milling-tool", "方肩铣刀具", "indexable-milling", "narrower"),
        ("face-milling-tool", "面铣刀具", "indexable-milling", "narrower"),
        ("high-feed-milling-tool", "高进给铣削刀具", "indexable-milling", "narrower"),
        ("profile-milling-tool", "仿形铣刀具", "indexable-milling", "narrower"),
        ("slot-milling-tool", "槽铣刀具", "indexable-milling", "narrower"),
    ],
}

HEADER = {
    "process": "# ---- Gap-driven aliases and stage/condition concepts (see reports/vocab_gap_patch.json) ----",
    "tool": "# ---- Gap-driven aliases and milling tool subtypes (see reports/vocab_gap_patch.json) ----",
    "material": "# ---- Gap-driven aliases for generic material labels (see reports/vocab_gap_patch.json) ----",
}


def main() -> int:
    files = {stem: VOCAB / (stem + ".ttl") for stem in ("process", "tool", "material")}
    text = {stem: p.read_text(encoding="utf-8") for stem, p in files.items()}

    # Guard: patch marker must be absent (idempotency).
    for stem, t in text.items():
        assert HEADER[stem] not in t, "already patched: " + stem

    # 1) append new concept declarations
    for stem, concepts in NEW_CONCEPTS.items():
        lines = ["", HEADER[stem]]
        for uri, label, broader, kind in concepts:
            if kind == "top":
                lines.append(
                    'v:%s a skos:Concept ;\n'
                    '    skos:prefLabel "%s"@zh ;\n'
                    '    skos:topConceptOf v:scheme ;\n'
                    '    skos:inScheme v:scheme .' % (uri, label)
                )
            else:
                lines.append(
                    'v:%s a skos:Concept ;\n'
                    '    skos:prefLabel "%s"@zh ;\n'
                    '    skos:broader v:%s ;\n'
                    '    skos:inScheme v:scheme .' % (uri, label, broader)
                )
        text[stem] = text[stem].rstrip("\n") + "\n" + "\n".join(lines) + "\n"

    # 2) append altLabel statements onto existing concepts.
    #    Group by (scheme, target) to keep the Turtle compact.
    grouped: dict[tuple[str, str], list[str]] = {}
    for term, (stem, action, target, _note) in PLAN.items():
        if action == "alt":
            grouped.setdefault((stem, target), []).append(term)
    for (stem, target), terms in sorted(grouped.items()):
        vals = ', '.join('"%s"@zh' % t for t in sorted(terms))
        stmt = "v:%s skos:altLabel %s ." % (target, vals)
        assert stmt not in text[stem], "duplicate alias statement: " + stmt
        text[stem] = text[stem].rstrip("\n") + "\n" + stmt + "\n"

    # 3) write back
    for stem, p in files.items():
        p.write_text(text[stem], encoding="utf-8")

    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(
        json.dumps(
            {
                "purpose": "close term-resolution gaps observed in the Jinlu manual and three vendor catalogues",
                "distinct_terms_addressed": sorted(PLAN),
                "mechanisms": {
                    "altLabel": sorted(t for t, v in PLAN.items() if v[1] == "alt"),
                    "newConcept": sorted(t for t, v in PLAN.items() if v[1] == "new"),
                },
                "plan": {k: {"scheme": v[0], "action": v[1], "target": v[2], "note": v[3]} for k, v in PLAN.items()},
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    n_alt = sum(1 for v in PLAN.values() if v[1] == "alt")
    n_new = sum(1 for v in PLAN.values() if v[1] == "new")
    print("patched %d terms (%d aliases, %d new concepts)" % (len(PLAN), n_alt, n_new))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
