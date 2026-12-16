"""Generate docs/vocabulary.md from the five SKOS taxonomy trees.

Renders every concept with its bilingual prefLabels, aliases (altLabel),
provenance (scopeNote), and its position in the broader/narrower hierarchy.
The page is a *view* of vocabulary/*.ttl — regenerate it after any vocabulary
change; never hand-edit it.

    python -m scripts.generate_vocab_doc
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

from rdflib import Graph, Namespace, RDF, URIRef

SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "vocabulary.md"

SCHEMES = [
    ("tool", "刀具类 / Cutting tools"),
    ("process", "加工方式 / Machining processes"),
    ("material", "工件材料 / Workpiece materials"),
    ("manufacturer", "厂商 / Manufacturers"),
    ("cutting-param", "切削参数 / Cutting parameters"),
]


def labels(g: Graph, c: URIRef, pred) -> list:
    return sorted(g.objects(c, pred), key=lambda l: (l.language != "zh", str(l)))


def render_scheme(g: Graph, stem: str, title: str) -> str:
    scheme = URIRef(f"https://example.org/cutting-tool/vocabulary/{stem}#scheme")
    top = sorted(g.subjects(SKOS.topConceptOf, scheme), key=str)
    children = defaultdict(list)
    for c, b in g.subject_objects(SKOS.broader):
        children[b].append(c)
    lines = [
        f"## {title}\n",
        f"Scheme IRI: `{scheme}`\n",
        "<details open>\n<summary>树状视图（点击折叠/展开）</summary>\n",
    ]
    visited: set = set()

    def walk(c: URIRef, depth: int) -> None:
        visited.add(c)
        pref = labels(g, c, SKOS.prefLabel)
        name = " / ".join(str(l) for l in pref) or c.split("#")[-1]
        alt = labels(g, c, SKOS.altLabel)
        notes = list(g.objects(c, SKOS.scopeNote))
        bullet = "  " * depth + f"- **{name}**"
        if alt:
            bullet += " — 别名: " + "; ".join(sorted(str(a) for a in alt))
        lines.append(bullet)
        for note in notes:
            lines.append("  " * (depth + 1) + f"> {note}")
        for ch in sorted(children.get(c, []), key=str):
            walk(ch, depth + 1)

    for t in top:
        walk(t, 0)
    # Concepts that are neither top nor reachable via broader (shouldn't happen;
    # surface it rather than silently dropping them)
    orphans = [c for c in set(g.subjects(RDF.type, SKOS.Concept)) - visited]
    for c in sorted(orphans, key=str):
        lines.append(f"- ⚠️ **orphan concept (no broader/top link): {c}**")
    lines.append("\n</details>\n")

    # Flat list with full details
    lines.append("<details>\n<summary>完整清单（含 IRI、全部标签与溯源）</summary>\n")
    lines.append("| 概念 | prefLabel | altLabel | scopeNote | IRI |")
    lines.append("| --- | --- | --- | --- | --- |")
    for c in sorted(g.subjects(RDF.type, SKOS.Concept), key=str):
        pref = " / ".join(str(l) for l in labels(g, c, SKOS.prefLabel))
        alt = "; ".join(sorted(str(a) for a in labels(g, c, SKOS.altLabel)))
        note = "; ".join(sorted(str(n) for n in g.objects(c, SKOS.scopeNote)))
        lines.append(f"| | {pref} | {alt} | {note} | `{c}` |")
    lines.append("\n</details>\n")
    return "\n".join(lines)


def main() -> int:
    total = 0
    parts = [
        "# 受控词表 / Controlled Vocabularies\n",
        "> **本文档由 `vocabulary/*.ttl` 自动生成**（`python -m scripts.generate_vocab_doc`），"
        "请勿手改。新增概念或别名请修改 TTL 源文件后重新生成。概念总数与 SKOS 合法性由 "
        "`python -m scripts.validate_skos` 校验。\n",
    ]
    for stem, title in SCHEMES:
        path = ROOT / "vocabulary" / f"{stem}.ttl"
        g = Graph().parse(path, format="turtle")
        n = len(list(g.subjects(RDF.type, SKOS.Concept)))
        total += n
        parts.append(render_scheme(g, stem, title))
    parts.insert(1, f"\n**5 棵分类树，共 {total} 个概念。**\n")
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({total} concepts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
