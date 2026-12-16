# Industrial Cutting Tool Ontology

**An ontology-driven, validation-first foundation for coherent cutting-tool knowledge graphs — one semantic framework for every manufacturer's catalog data.**

![license: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![python: 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![status: engineering baseline](https://img.shields.io/badge/status-engineering%20baseline-orange.svg)
[![CI](https://github.com/happy-momo/Industrial-cutting-tool-Graph-ontology/actions/workflows/ci.yml/badge.svg)](https://github.com/happy-momo/Industrial-cutting-tool-Graph-ontology/actions/workflows/ci.yml)
![PRs: welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

[简体中文](README.zh-CN.md) | **English**

> **Project status:** v1.4.x engineering baseline. The generators and offline validations are implemented; this is **not a production-ready tooling-recommendation system**, and no live Neo4j deployment or full OWL DL reasoning run is claimed.

## Why this project exists

Industrial catalogs speak different dialects — the same concept is "ISO车削" to one maker and "普通车削" to another. This project grew out of master's research on property-graph schema design and became an open, standardized way to represent and align heterogeneous cutting-tool data from any manufacturer: a semantic foundation that data-hungry systems (including AI) can rely on. The full origin story is preserved in [`docs/origin.md`](docs/origin.md).

## Table of Contents

- [Why this project exists](#why-this-project-exists)
- [Overview](#overview)
- [Tech stack](#tech-stack)
- [Architecture and sources of authority](#architecture-and-sources-of-authority)
- [Domain model](#domain-model)
- [Graph model](#graph-model)
- [Requirements](#requirements)
- [Quick start](#quick-start)
- [Using a schema and validating data](#using-a-schema-and-validating-data)
- [Project layout](#project-layout)
- [Current verification baseline](#current-verification-baseline)
- [Roadmap](#roadmap)
- [Maintaining and extending the schema](#maintaining-and-extending-the-schema)
- [Data provenance and safety](#data-provenance-and-safety)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [Security](#security)
- [Background & acknowledgments](#background--acknowledgments)
- [Acknowledgment of standards](#acknowledgment-of-standards)

## Overview

Industrial cutting-tool catalogs use heterogeneous terminology and structures for inserts, holders, solid tools, tool grades, workpiece materials, machining methods, and recommended cutting parameters. This project establishes a common semantic vocabulary and machine-readable contracts to reduce schema drift across RDF data, JSON interfaces, and a Neo4j property-graph projection.

**What it does**

- Models domain classes and object/data properties in **OWL 2**.
- Maintains controlled classification vocabularies in **SKOS** (five taxonomy trees: cutting tools, machining processes, materials, manufacturers, and cutting parameters), rather than treating every domain taxonomy term as an OWL class. `skos:altLabel` records cross-manufacturer naming variants (e.g. `ISO车削` for `普通车削加工`).
- Treats the controlled vocabulary as the **enforceable value-space** of the closed-world classes: `ToolType` / `ProcessMethod` / `MaterialClass` carry a required `concept_ref` pointing at a real concept in their bound scheme. `src/resolve_skos.py` resolves manufacturer aliases to canonical concept URIs and surfaces cross-scheme ambiguity for human review rather than guessing.
- Uses a controlled **field registry** to generate JSON Schema, SHACL field constraints, and Neo4j Cypher constraint scripts.
- Runs offline checks for OWL vocabulary alignment, JSON validity, SHACL positive/negative fixtures, documented model identifiers, and projected constraint coverage.
- Records verification results in a machine-readable report.

**Out of scope in this release:** full catalog ingestion, vendor-independent product property verification, engineering-grade cutting recommendations, live-database deployment, and complete OWL DL consistency proofs.

## Tech stack

| Concern | Technology |
| --- | --- |
| Semantic model | **OWL 2** (`ontology/cutting-tool.owl`) |
| Controlled vocabulary | **SKOS** (`vocabulary/*.ttl`, 5 taxonomies, 136 concepts) |
| RDF data validation | **SHACL** (`shapes/generated-shapes.ttl`, `shapes/relation-shapes.ttl`) |
| Data-exchange contract | **JSON Schema Draft 2020-12** (`schemas/`) |
| Graph projection | **Neo4j Cypher** constraints (`neo4j/`) |
| Constraint contract / source of truth | **YAML** field registry + mapping (`contract/`, `mappings/`) |
| Runtime | **Python 3.10+** (`rdflib`, `pyshacl`, `jsonschema`, `PyYAML`) |
| Pipeline & CI | `generate_constraints` → `verify_consistency` → `validate_skos` → `pytest`, GitHub Actions |

## Architecture and sources of authority

| Layer | Role | Location |
| --- | --- | --- |
| OWL | Semantic definitions, class taxonomy and property meaning | `ontology/cutting-tool.owl` |
| SKOS | Controlled classification vocabulary | `vocabulary/` |
| Field contract | Required fields, types, ranges, patterns, enums | `contract/field-registry.yaml` |
| Mapping | Field/property labels and graph projection conventions | `mappings/ontology-neo4j.yaml` |
| SHACL | Generated RDF data-shape checks | `shapes/generated-shapes.ttl` |
| JSON Schema | Generated JSON object validation | `schemas/` |
| Neo4j | Generated Community uniqueness / Enterprise existence constraints | `neo4j/` |

The OWL ontology is the **semantic authority**, while the registry is the **validation-rule authority**. They are aligned by mapping and cross-layer tests. OWL's open-world semantics must not be mistaken for a closed-world input validator. Neither SHACL nor database constraints fully replace application-level business validation.

**Generation pipeline:**

```mermaid
flowchart TD
    OWL["ontology/cutting-tool.owl (OWL semantic authority)"]
    REG["contract/field-registry.yaml (validation authority)"]
    MAP["mappings/ontology-neo4j.yaml (projection)"]
    GEN["src/generate_constraints.py"]
    JSON["schemas/*.schema.json"]
    SHAPES["shapes/*.ttl"]
    NEO["neo4j/*.cypher"]
    VER["src/verify_consistency.py (cross-layer checks)"]

    OWL & REG & MAP --> GEN
    GEN --> JSON
    GEN --> SHAPES
    GEN --> NEO
    JSON --> VER
    SHAPES --> VER
    OWL --> VER
    NEO --> VER
    VER -.->|writes reports/verification.json| REP[reports/verification.json]

    SKOS["vocabulary/*.ttl (SKOS value-space)"]
    RSLV["src/resolve_skos.py (alias -> canonical concept)"]
    VAL["src/validator.py (application checks + concept_ref)"]
    VSKOS["scripts/validate_skos.py (RDF + concept_ref resolution)"]
    CI["CI: generate -> verify -> validate_skos -> pytest -> drift"]

    SKOS --> RSLV
    RSLV --> VAL
    RSLV --> VSKOS
    SKOS --> VSKOS
    REG --> VAL
    VAL --> CI
    VER --> CI
```

## Domain model

The baseline covers 24 modeled entity classes, including:

- **Products:** `Tool`, `Insert`, `Holder`, `SolidTool`, `InsertSpecification`
- **Materials:** `ToolGrade`, `MaterialSubstrate`, `MaterialCoating`, `MaterialGrade`, `Workpiece`
- **Classification:** `ToolType`, `ProcessMethod`, `MaterialClass`, `SubstrateType`
- **Catalogs:** `Manufacturer`, `ProductSeries`, `CatalogCategory`
- **Recommendations and evidence:** `CuttingRecommendation`, `CuttingCondition`, `CuttingParam`, `SourceDocument`, `SourceEvidence`

Example use cases: cross-catalog lookup, tool-grade-to-material matching candidates, verified insert/holder compatibility, constraint-aware cutting-parameter records, and evidence traceability. **Candidate compatibility is not a verified fit, and a record is not operational machining advice.**

**OWL class hierarchy** (every concrete class is an `Entity`):

```mermaid
classDiagram
    direction LR
    class Entity
    class Tool
    class Insert
    class Holder
    class SolidTool
    class InsertSpecification
    class ToolType
    class ProcessMethod
    class MaterialClass
    class SubstrateType
    class ToolGrade
    class MaterialSubstrate
    class MaterialCoating
    class CoatingProcess
    class MaterialGrade
    class Workpiece
    class Manufacturer
    class ProductSeries
    class CatalogCategory
    class CuttingRecommendation
    class CuttingCondition
    class CuttingParam
    class SourceDocument
    class SourceEvidence
    Entity <|-- Tool
    Tool <|-- Insert
    Tool <|-- Holder
    Tool <|-- SolidTool
    Entity <|-- InsertSpecification
    Entity <|-- ToolType
    Entity <|-- ProcessMethod
    Entity <|-- MaterialClass
    Entity <|-- SubstrateType
    Entity <|-- ToolGrade
    Entity <|-- MaterialSubstrate
    Entity <|-- MaterialCoating
    Entity <|-- CoatingProcess
    Entity <|-- MaterialGrade
    Entity <|-- Workpiece
    Entity <|-- Manufacturer
    Entity <|-- ProductSeries
    Entity <|-- CatalogCategory
    Entity <|-- CuttingRecommendation
    Entity <|-- CuttingCondition
    Entity <|-- CuttingParam
    Entity <|-- SourceDocument
    Entity <|-- SourceEvidence
```

**Controlled vocabulary is the value-space** of the closed-world classes — `ToolType`, `ProcessMethod` and `MaterialClass` carry a required `concept_ref` anchored to a real concept in their bound scheme:

```mermaid
flowchart LR
    TT["ToolType"] -->|"concept_ref (required)"| TS["SKOS · vocabulary/tool.ttl"]
    PM["ProcessMethod"] -->|"concept_ref (required)"| PS["SKOS · vocabulary/process.ttl"]
    MC["MaterialClass"] -->|"concept_ref (required)"| MS["SKOS · vocabulary/material.ttl"]
    ISO["MaterialClass.iso_code = P | M | K | N | S | H"] --> MC
```

The five SKOS taxonomies are trees (representative: cutting-tool taxonomy; concept names are shown in Chinese as they are used in vendor catalogs — the bilingual labels, aliases, and provenance for all 136 concepts are in [`docs/vocabulary.md`](docs/vocabulary.md)):

```mermaid
mindmap
  root((cutting-tool taxonomy))
    普通车削刀具
      车削刀片
        硬质合金刀片
        金属陶瓷刀片
        PCBN/PCD刀片
      车削刀杆
        外圆车削刀杆
        内孔车削刀杆
    切断切槽刀具
      切断切槽刀片
      切断切槽刀杆
    螺纹加工刀具
      螺纹加工刀片
      螺纹加工刀杆
    铣削刀具
      可转位铣削刀具
      整体铣刀
    孔加工刀具
      整体钻头
      可转位钻头
```

## Graph model

The Neo4j projection renders every entity class as a node and every registered relationship as an edge. Concrete tool labels `Insert`/`Holder`/`SolidTool` are separate Neo4j labels rather than `Tool` sub-edges; the relationship graph is split into three semantic clusters for readability.

```mermaid
graph TD
    M[Manufacturer] --hasSeries--> PS[ProductSeries]
    M --hasCatalogCategory--> CC[CatalogCategory]
    PS --hasProduct--> T[Tool]
    T --inSeries--> PS
    CC --mapsToType--> TY[ToolType]
    T --hasType--> TY
    T --supportsMethod--> PM[ProcessMethod]
    T --hasGrade--> G[ToolGrade]
    I[Insert] --fitsWith--> H[Holder]
    I --conformsTo--> SP[InsertSpecification]
    H --acceptsSpec--> SP
```

```mermaid
graph TD
    G[ToolGrade] --hasSubstrate--> SUB[MaterialSubstrate]
    G --hasCoating--> COAT[MaterialCoating]
    SUB --hasSubstrateType--> ST[SubstrateType]
    COAT --usesCoatingProcess--> CP[CoatingProcess]
    G --suitableFor--> MC[MaterialClass]
    MG[MaterialGrade] --classifiedAs--> MC
    WP[Workpiece] --madeOf--> MG
```

```mermaid
graph TD
    R[CuttingRecommendation] --hasCondition--> C[CuttingCondition]
    R --hasParam--> P[CuttingParam]
    R --supportedBy--> E[SourceEvidence]
    E --fromDocument--> D[SourceDocument]
    R --forTool--> T[Tool]
    R --forSeries--> S[ProductSeries]
    R --forGrade--> G[ToolGrade]
    R --forMaterialClass--> M[MaterialClass]
    R --forMaterialGrade--> MG[MaterialGrade]
    R --usesMethod--> PM[ProcessMethod]
```

## Requirements

- Python 3.10+ (recommended)
- See [`requirements.txt`](requirements.txt) for all Python dependencies.
- A Neo4j server is **not** needed for offline generation and verification. Live database use requires a separately provisioned compatible server and permissions.

The project also ships PEP 621 metadata (`pyproject.toml`): `pip install -e .` validates the metadata and registers the dependency ranges. This is an artifact-and-tooling repository rather than a PyPI library, so the entry points still run from the repository root as shown below.

## Quick start

From the repository root:

```bash
python -m venv .venv
```

Activate the environment on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and run checks:

```bash
python -m pip install -e ".[dev]"    # metadata + runtime deps + pytest
python -m src.generate_constraints
python -m src.verify_consistency
python -m scripts.validate_skos
python -m pytest tests/ -q
```

> Prefer plain requirements? `python -m pip install -r requirements.txt` plus `python -m pip install pytest` works the same way — the dev extra just bundles them.

> **Skipped tests are not passing tests.** The live-Neo4j tests (load order, relationship rules, ingestion) skip silently when no server is reachable, so a green run on a DB-less machine does not cover them. To exercise the full suite, start the pilot database first and re-run:
>
> ```bash
> bash pilot/run_neo4j.sh        # Docker; ports configurable via NEO4J_HTTP_PORT / NEO4J_BOLT_PORT
> python -m pytest tests/ -q     # the online tests now run instead of skipping
> ```

The generator updates `schemas/`, `shapes/generated-shapes.ttl`, and the two `neo4j/*constraints.cypher` files. The verifier writes `reports/verification.json`; it also warns when regeneration changed an existing artifact (a hand-edited file in `schemas/` or `neo4j/` would otherwise be silently overwritten — the sources of truth are the registry and the mapping, never the generated outputs).

## Using a schema and validating data

You can validate a JSON instance, for example [`examples/Insert.json`](examples/Insert.json), against the generated Insert schema:

```python
import json
from pathlib import Path
from jsonschema import validate

schema = json.loads(Path('schemas/Insert.schema.json').read_text(encoding='utf-8'))
data = json.loads(Path('examples/Insert.json').read_text(encoding='utf-8'))
validate(instance=data, schema=schema)
print('Valid')
```

For RDF integrity checks, refer to `src/verify_consistency.py`, which invokes `pyshacl` with the generated Shacl shapes and the ontology graph. For cross-field recommendation checks (range ordering, recommended-speed bounds, `feed_type`/`feed_unit` consistency), see `src/validator.py`. Relationship-level integrity (evidence traceability, insert/holder mounting contract, in-range recommended speeds, unit consistency) is expressed as SHACL rules in `shapes/relation-shapes.ttl`; pass both generated and relation shapes to `pyshacl` for full closed-world enforcement.

> **Validating a `RecommendationRecord`:** the record schema carries an `$id` and relative `$ref`s, so the plain `jsonschema.validate(instance, schema)` snippet above fails on it (`Unresolvable`). Use the application entry instead — it resolves every `$ref` offline and adds the scope/material-target checks:
>
> ```python
> from src.validator import validate_recommendation
> errors = validate_recommendation(record)   # [] means valid
> ```

The controlled classification vocabularies under `vocabulary/` are validated for RDF/SKOS well-formedness, and every `concept_ref` used by examples is resolved against them (an unresolved reference fails the check):

```bash
python -m scripts.validate_skos
```

**Normalizing manufacturer terms to canonical concepts:** the controlled vocabulary is the *value-space* of the closed-world classes, and `src/resolve_skos.py` maps any canonical label or manufacturer alias back to the stable concept URI. Terms that resolve to more than one concept are surfaced as ambiguity (e.g. `钻削` names both milling and hole-making; material's two distinct `硬质合金` branches) rather than guessed:

```bash
python -m src.resolve_skos --term "ISO车削"
# https://example.org/cutting-tool/vocabulary/process#turning
python -m src.resolve_skos --report   # full alias -> canonical ledger
```

To anchor a `ToolType` / `ProcessMethod` / `MaterialClass` instance to the vocabulary, set its required `concept_ref` to a concept URI in the class's bound scheme (`tool`, `process`, `material`). The application validator rejects any `concept_ref` that does not resolve inside that scheme.

```mermaid
flowchart LR
    TERM["manufacturer term<br/>(e.g. Seco 'ISO车削')"]
    RES["resolve_skos.resolve(term, scheme)"]
    CANON["canonical concept URI<br/>(process#turning)"]
    BOUND["class.concept_ref → concept"]
    AMB["ambiguous → human tie-break<br/>(e.g. '钻削' → milling AND hole-making)"]

    TERM --> RES
    RES -->|1 hit| CANON
    RES -->|>1 hit| AMB
    CANON --> BOUND
    AMB -.->|"decide, then re-resolve"| RES
```

**On `RecommendationRecord`:** this JSON schema is an *aggregate view* used for the recommendation-input contract (a `CuttingRecommendation` together with its `links` to other entities). It is intentionally **not** an OWL class and is therefore **absent from the field registry** — register new OWL entities in `contract/field-registry.yaml` and they are projected into `schemas/`, `shapes/`, and `neo4j/` automatically.

## End-to-end pilot (`pilot/`)

A small-batch proof that the architecture carries a real repository pipeline
`standardize → validate → project → load Neo4j → query`, reusing the existing
authority layers (OWL / SKOS / field registry / `ontology-neo4j.yaml`) and **without
modifying `src/`**. See [`pilot/README.md`](pilot/README.md). Verified outcome: a
12-node / 13-relationship subgraph validates, projects to deterministic Cypher,
loads into a local Docker Neo4j 5-community, and answers
3/3 representative queries (series traversal, grade→material suitability,
evidence-backed recommendation chain). Pilot data are development fixtures, not
production product specifications.

> **Prerequisite:** the `neo4j` driver is an *optional* dependency — the offline
> pipeline never needs it. The pilot and the online tests do:
>
> ```bash
> pip install neo4j   # or: pip install -e ".[neo4j]"
> ```

```bash
bash pilot/run_neo4j.sh        # start local Neo4j (host ports configurable via NEO4J_HTTP_PORT / NEO4J_BOLT_PORT)
python -m pilot.load_neo4j     # validate + load the toy subgraph (checks online invariants)
python -m pilot.query_neo4j    # run representative queries (expect ALL_QUERIES_PASS)
python -m pilot.verify_neo4j_rules   # online relationship rules from shapes/relation-shapes.ttl
```

The `relation-shapes.ttl` invariants (evidence traceability, mounting contract, unit
consistency, recommended-speed range) are mirrored as violation-detecting Cypher
checks in `pilot/neo4j_rules.py`, so the offline SHACL rules have an executable
equivalent on the live graph (`verify_neo4j_rules` exits non-zero on any violation).
R1–R4 are the relationship-level rules; R5 is a node-level rule mirroring the
vocabulary-binding invariant (controlled-class nodes must anchor `conceptRef` under
`VOCAB_BASE`). The offline validator and the online rules share their data sources
so the two sides cannot drift: `R4` and `src/validator.py` both derive the
feed-type/feed-unit pairing from `src/feed_units.py`, and id-uniqueness constraints
emitted by the projector and by `neo4j/community-constraints.cypher` come from the
single builder `src/neo4j_constraints.py`. In addition, `pilot.load_neo4j` performs a
self-contained load: the dataset's own ids are pre-deleted before the MERGEs, so
any load order is idempotent and two datasets reusing an id string with different
node types (the toy catalog's `DOC-001` is a SourceDocument while the
document-anchored sample's is an Insert) no longer trip the uniqueness constraint.

The document-anchored fixture `examples/document-anchored-tool-identifiers.json` is a
contract-compliant, near-real ingestion sample: its non-contract fields are cleaned, and
its tool records are anchored through a `forTool → supportedBy → fromDocument`
provenance chain. It validates, projects, and loads into the same pipeline — see
`tests/test_document_identifiers.py`.

## Project layout

```text
ontology/        OWL ontology definition
vocabulary/      SKOS controlled vocabularies
pilot/           End-to-end subgraph pilot (optional, non-invasive)
contract/        Field specification and constraint source
mappings/        OWL / data / Neo4j naming and relation mapping
schemas/         Generated JSON Schemas
shapes/          Generated SHACL shapes
neo4j/           Generated Cypher constraint scripts
src/             Constraint generator and validators
examples/        JSON, RDF, and document-anchored identifier fixtures
tests/           Regression and negative test cases
reports/         Verification results
docs/            Design decisions, validation boundaries, and analysis
```

The five SKOS vocabularies (136 concepts with cross-manufacturer aliases and provenance) are browsable in the generated [`docs/vocabulary.md`](docs/vocabulary.md); regenerate it with `python -m scripts.generate_vocab_doc` after changing `vocabulary/*.ttl`.

For the full design rationale — the method, semantic-modeling conventions, engineering constraints, and the verification evidence behind this baseline — read the design reports: [`docs/design-report.zh-CN.md`](docs/design-report.zh-CN.md) (中文) and [`docs/Industrial_Cutting_Tool_Ontology_Design_Report_EN.md`](docs/Industrial_Cutting_Tool_Ontology_Design_Report_EN.md) (English).

## Current verification baseline

The packaged verification run reports **398 successful offline checks with zero failures**, covers the **8 tool/grade identifiers recorded in the 11-entity document-anchored sample** (`examples/document-anchored-tool-identifiers.json`), and passes the **full regression suite** (live count on the CI badge above; last counted at 78) across the JSON / SHACL / SKOS routes, vocabulary-enforced semantic alignment, RecommendationRecord aggregate-view validation, and the live-Neo4j relationship rules and cross-dataset load-order checks. See [`reports/verification.json`](reports/verification.json) for the exact recorded results. These checks **do not establish product-specification accuracy** — the identifier examples reflect recorded strings, not independently verified manufacturer datasheets.

## Roadmap

Deliberately **not in scope** for this release, in rough priority order:

- **Production data & deployment.** Audited vendor catalog ingestion, live Neo4j DDL + Cypher transaction tests, and a persistent project-owned namespace (today the namespace is a placeholder).
- **Deeper validation.** Full OWL DL reasoner consistency proofs, richer structural SHACL rules, a `toolStatus` / `recommendationStatus` split, and more SHACL-SPARQL relationship rules.
- **Application integration.** GraphRAG / agent query examples, reusable query scaffolds, and vendor-specific machining-condition handling with load/performance evaluation.

Also on the radar (smaller, good first contributions): migrating `src/validator.py` off the deprecated `jsonschema.RefResolver` (to the `referencing` library before any jsonschema v5 upgrade), expanding the traditional→simplified normalization table in `src/resolve_skos.py`, and a Windows CI leg for the encoding-sensitive paths.

The next milestone is vocabulary-driven catalog ingestion end-to-end: normalize a sampled real catalog into the schema, project it to Neo4j, and verify queries against it.

## Maintaining and extending the schema

1. Define or modify semantic classes/properties in `ontology/cutting-tool.owl`.
2. Revise the field obligations in `contract/field-registry.yaml` and name projections in `mappings/ontology-neo4j.yaml`.
3. Extend SKOS trees under `vocabulary/` for new taxonomy terms (add `skos:scopeNote` provenance for every cross-manufacturer `skos:altLabel`); add relationship-level rules to `shapes/relation-shapes.ttl` for new cross-node invariants.
4. Run the generator, the cross-layer verifier, and `python -m scripts.validate_skos`.
5. Regenerate the vocabulary page when `vocabulary/*.ttl` changed: `python -m scripts.generate_vocab_doc`.
6. Add positive and negative fixtures for new fields, classes, and relationships; extend `tests/test_regression.py` and `tests/test_semantic_alignment.py` accordingly.
7. Review generated diffs before committing; perform supported Neo4j integration tests separately.

**Known semantic pitfall:** the shared `status` property must not acquire multiple `rdfs:domain` statements that imply unrelated classes. This version avoids that error; a future migration may use `toolStatus` and `recommendationStatus`.

**URI policy:** `https://example.org/` is a placeholder namespace. The single source of truth for it is `src/namespaces.py` (`ON_BASE` / `VOCAB_BASE`); every generated artifact (shapes, schemas, constraints), the generator, scripts, and tests derive from it. To adopt a persistent project-owned namespace, change the two constants **there**, run `python -m src.generate_constraints`, and re-run the full regression. Do not hand-edit `example.org` elsewhere.

## Data provenance and safety

Examples are development fixtures and symbolic identifiers, **not authenticated product recommendations**. Never infer actual performance, insert/holder fit, speed/feed/depth values, or equipment safety from the example dataset. Production ingestion should retain source publication, revision, page/table evidence, review status, measurement units, and applicability conditions.

## Troubleshooting

Issues real users have hit, in the order they tend to occur:

- **`cannot import name 'GraphDatabase' from 'neo4j' (unknown location)`** — the generated `neo4j/` constraint directory at the repo root shadows the real driver package when the driver is not installed (bare `import neo4j` resolves to that nameless directory). If you actually need the driver (pilot / online tests), install it (`pip install neo4j`); if you only use the offline pipeline, this error means a test or script expected the driver — the test suite skips cleanly without it, so a collection *error* usually means an outdated checkout.
- **Tests skipped on your machine but listed in the README as passing** — the live-Neo4j tests skip silently when no server is reachable. Skipped ≠ passing; see the warning in [Quick start](#quick-start). Start the pilot DB and re-run to exercise them.
- **`UnicodeDecodeError` / mojibake when reading `reports/verification.json` or examples on Windows** — the repo is UTF-8 throughout; ensure your reader/editor uses UTF-8 (the project writes all files with explicit `encoding='utf-8'`). A legacy GBK-locale default is the usual culprit.
- **`Neo4j ready` never appears / port conflict when starting the pilot DB** — another local Neo4j is probably holding the ports. Override them: `NEO4J_HTTP_PORT=7475 NEO4J_BOLT_PORT=7689 bash pilot/run_neo4j.sh`, and point the pilot at it via `NEO4J_BOLT_URI` if you changed the bolt port.
- **`Unresolvable` when validating a `RecommendationRecord` with plain `jsonschema.validate`** — use `validate_recommendation` from `src.validator` instead; see the note in [Using a schema and validating data](#using-a-schema-and-validating-data).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for style, testing, review, and issue-reporting guidelines. Please do not add personal, student, university, or confidential company details to documentation, examples, commits, or issue attachments. Use anonymized test fixtures and source data that you are permitted to redistribute.

## Security

See [SECURITY.md](SECURITY.md). Please avoid disclosing secrets, customer data, internal catalog extracts, or operational credentials in public reports.

## Background & acknowledgments

This project began as research on property-graph schema design and was reworked over several years in industry into the ontology-driven foundation you see here. The full personal origin story — the research, the lessons, and the gratitude behind it — is preserved in [`docs/origin.md`](docs/origin.md). It is kept separate so the technical documentation stays concise; the ideas and the intent are part of the project regardless.

**Citing this project:** machine-readable citation metadata lives in [`CITATION.cff`](CITATION.cff) (GitHub renders a "Cite this repository" button from it once issues are enabled).

## Acknowledgment of standards

The project uses W3C OWL 2, SKOS and SHACL conventions, JSON Schema Draft 2020-12, and Neo4j Cypher concepts. These references describe technical interoperability and do not imply endorsement.
