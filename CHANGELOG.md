# Changelog / 更新日志

All notable changes to this project should be recorded here. Versions refer to engineering baselines, not production certification.

## [1.4.6-oss] - 2026-12-22 - Vocabulary gap repair and OWL DL reasoner check

Closes the term gaps identified by the two coverage experiments in the
companion paper (16 unresolved manual concept terms + 24 unresolved
cross-vendor catalogue terms). Resolution, validation and reasoner behavior
are unchanged; the vocabulary only grows.

- Added 10 SKOS concepts: finish class (finish / semi-finish / rough),
  cut continuity (continuous / interrupted cutting) in `process.ttl`;
  five indexable-milling subtypes (square-shoulder / face / high-feed /
  copying / slot milling) in `tool.ttl`. Concept total 136 → 146.
- Added 16 `skos:altLabel` aliases on existing concepts (vendor naming
  variants for turning, parting/grooving, milling, profiling, materials,
  coatings and tool forms). Alternative-label total 10 → 26.
- Added `src/owl_dl_check.py`: OWL 2 DL consistency check with the HermiT
  reasoner (via owlready2). Result recorded in
  `reports/owl_dl_check.json`: consistent, 0 unsatisfiable classes,
  0 inferred strict subclass relations (24 classes / 28 object properties /
  39 data properties).
- Regenerated `docs/vocabulary.md` (146 concepts).
- Re-verified after the change: `python -m src.verify_consistency` 398/0
  PASS; `python -m scripts.validate_skos` PASS; coverage experiments rerun
  against this vocabulary: manual concept-term coverage 71.4% → 100%
  (56 terms), cross-vendor single-match rate 50.9% → 94.5% (55 terms).

## [1.4.5-oss] - 2026-12-16 - Open-source readiness baseline

Repository-infrastructure work so the project is installable, citable and
contributable; no validation behavior changed.

- Added `pyproject.toml` (PEP 621): project metadata, dependency ranges,
  `[project.optional-dependencies]` (`neo4j` for the pilot driver, `dev` for
  pytest) and pytest config. `pip install -e .` now validates metadata; the
  repo ships as artifacts + tooling, so `packages = []` is intentional.
- CI now runs a Python 3.10 / 3.11 / 3.12 matrix (previously 3.11 only).
- Replaced the stale hand-written "tests: N passing" badge with the dynamic
  CI workflow badge in both READMEs (the static number had drifted from the
  actual suite and would keep rotting).
- Added contributor infrastructure: issue templates (bug / feature, YAML
  forms with the "verify artifacts are in sync" pre-flight check and the
  anonymized-data rule), a PR template whose checklist centers on
  regenerate-don't-hand-edit, and a Discussions contact link.
- Added `CITATION.cff` (v1.2.0) so the project is citable; DOI is a marked
  placeholder until one is minted (e.g. via Zenodo).
- Renamed `docs/工业刀具知识图谱本体设计报告.md` → `docs/design-report.zh-CN.md`
  (URL-safe filename; no inbound links existed).
- Added `scripts/generate_vocab_doc.py` and the generated `docs/vocabulary.md`:
  a browsable bilingual view of the five SKOS trees (labels, aliases,
  `skos:scopeNote` provenance, hierarchy). Regenerate after vocabulary
  changes; never hand-edit. The generator surfaced that the three cutting
  quantity concepts (切削速度/进给量/切削深度) had no `skos:broader` link — they
  are now attached to the process-parameter branches, so the tree renders
  without orphans.
- Tagged `v1.4.4` (annotated) as the first referenceable release point.

## [1.4.4-hardening] - Deployment-environment adaptations from the four-level analysis

Follow-ups from the second four-level test pass, targeting the
deployment/environment boundary rather than core logic:

- `src/verify_consistency.py` now snapshots the byte-deterministic artifacts
  (`schemas/`, `neo4j/`) before regenerating and warns loudly when regeneration
  changes an existing file. Previously a hand-edit of a generated artifact was
  silently overwritten with no signal. The changed paths are also recorded in
  `reports/verification.json` under `regenerated_artifacts`. `generated-shapes.ttl`
  is deliberately not tracked (hash-based BNode serialization order; semantics
  covered by tests).
- Neo4j connection settings are single-sourced in `pilot/neo4j_config.py`
  (`NEO4J_BOLT_URI` / `NEO4J_USER` / `NEO4J_PASSWORD` environment variables,
  defaults unchanged), and `pilot/run_neo4j.sh` host ports are configurable via
  `NEO4J_HTTP_PORT` / `NEO4J_BOLT_PORT` (defaults 7475/7689 unchanged). The pilot
  previously hard-coded ports that collide with other local Neo4j instances —
  on this machine that conflict left all 7 online tests silently skipped.
- Documentation: READMEs now state that skipped online tests are NOT coverage
  (start the pilot DB, re-run), clarify the 8-identifiers/11-entities counting
  convention, and document that generated artifacts must never be hand-edited.
- Known technical debt (explicit): `src/validator.py` uses the deprecated
  `jsonschema.RefResolver`. It is scheduled for removal in jsonschema v5; migrate
  to the `referencing` library before any dependency upgrade beyond 4.x.

## [1.4.3-fixes] - Production-safety defects found by a second four-level test pass

A full unit / module / system / acceptance pass, including live-Neo4j runs and
a fresh-clone reproduction of the README quick start:

- Fixed `pilot/project_to_cypher.py`: `_esc(None)` produced the literal string `'None'`
  in the graph (a customer JSON with a null field silently polluted the data), and
  non-finite / non-scalar property values passed through. All three are now hard errors;
  null means "drop the key" (absent = omitted, per the registry notes).
- Fixed `src/validator.py`: NaN / Infinity passed `validate_entity` (`nan > x` is always
  False, so range-ordering checks were silently disabled and the R2 graph rule would
  compare garbage). Non-finite values are now rejected for every range pair and for
  `vc_recommended`. An unknown class name now returns a readable "unknown entity class"
  error instead of a bare `KeyError`.
- Fixed `pilot/load_neo4j.py`: an explicit catalog path passed on the command line was
  silently ignored — the default toy catalog was loaded and reported as success
  (`LOADED: 12 nodes, 13 relationships`) for data the user never supplied. The CLI now
  honors the positional path and rejects extra arguments.
- Documented the `RecommendationRecord` validation entry: the plain
  `jsonschema.validate` README snippet fails on the record schema (`Unresolvable` — its
  `$id` joins the relative `$ref`s to the unreachable placeholder namespace). Both READMEs
  now point to `validate_recommendation` explicitly.
- Added `tests/test_four_level_probes.py` pinning all of the above.

## [1.4.2-fixes] - Cross-layer validation defects found by four-level test pass

Defects surfaced by a full unit / module / system / user-completeness test pass (including live-Neo4j runs):

- Fixed `validate_recommendation` (src/validator.py): the resolver store was keyed by `$id`, but only the record schema has one — relative `$ref`s resolved to absolute URLs that missed the store and fell back to a remote fetch of the placeholder example.org namespace, so the offline user entry (`python -m scripts.validate`) always failed. The store now registers every schema under both its filename and its `$id`-joined URL.
- Fixed `examples/example.ttl`: `conceptRef` was written as an IRI while the field contract (and thus the generated SHACL shape and the JSON ingestion path) declares it a string — the SHACL step of `scripts/validate` failed on the shipped sample. The sample now carries `conceptRef` as a string literal, matching the contract.
- Fixed `pilot/load_neo4j.py`: loads are now self-contained (the dataset's own ids are pre-deleted before MERGE). Two datasets may reuse an id string with different node types (toy-catalog's DOC-001 is a SourceDocument, the document-anchored sample's is an Insert), which previously crashed the second load with a ConstraintError and left a partially loaded graph. Any load order is now idempotent; covered by new online tests (`tests/test_load_neo4j.py`).
- Fixed file writes in `src/` to pass `encoding='utf-8'` explicitly; `reports/verification.json` was written with the locale codec (GBK on zh-CN Windows) and became unreadable to UTF-8 consumers.
- Added `tests/test_recommendation_record.py` (offline: shipped example validates, scope-link and material-target negatives rejected, `python -m scripts.validate` exits 0) and `tests/test_load_neo4j.py` (online: both load orders succeed and repeats do not grow the graph).
- Documentation numbers refreshed: 398 offline checks (was 395), 69 regression tests (was 20), 5 online relationship rules incl. R5 (was 4).

## [1.4.1-pilot] - End-to-end subgraph pilot

Initial end-to-end validation that the architecture carries a real repository pipeline (`standardize → validate → project → load Neo4j → query`) without touching the core `src/` toolchain.

- Added `pilot/`: a self-contained two-fixture subgraph (positive 12 entities / 13 relationships; negative with cross-scheme / dangling `concept_ref` and an absent relation id).
- Added `pilot/validate_catalog.py` — reuses `src.validator.validate_entity` (+ `concept_ref` semantics) and adds relationship definition / id-integrity checks, including subclass-aware source/target matching (an `Insert` entity satisfies a declared `Tool` relation source).
- Added `pilot/project_to_cypher.py` — deterministic, repeatable Cypher (id-uniqueness constraints + node MERGE + relationship MATCH/MERGE), aligned to `mappings/ontology-neo4j.yaml`.
- Added `pilot/run_neo4j.sh` / `load_neo4j.py` / `query_neo4j.py` — Docker Neo4j 5-community on non-conflicting host ports (7475/7689) and driver-based load + representative queries.
- Verified end-to-end: 4 offline tests pass; `LOADED: 12 nodes, 13 relationships` in a live Neo4j; 3/3 representative queries pass (series traversal, grade→material suitability, evidence-backed recommendation chain); idempotent re-load stays 12/13; full baseline regression stays green.
- Landed "relationship invariants to the Neo4j side": added online relationship-rule checks in `pilot/` (`neo4j_rules.py`, `verify_neo4j_rules.py`) mirroring the four SHACL rules in `shapes/relation-shapes.ttl` as violation-detecting Cypher, run on load and via CLI (non-zero exit on violation); verified on the live graph: clean subgraph passes all 4, injected violations are detected, cleanup restores a clean pass.
- Centralized the project namespace into a single source of truth: `src/namespaces.py` (`ON_BASE` / `VOCAB_BASE`) now drives the generator, scripts and tests; the `example.org` placeholder value is retained, and swapping it is a two-line change + regenerate (single swap point, verified no drift by a regression test).
- Completed the document-anchored ingestion sample: `examples/document-anchored-tool-identifiers.json` is now a contract-compliant, near-real sample — non-contract fields (`description`/`verification_status`) are cleaned, and tool records are anchored via a `forTool → supportedBy → fromDocument` provenance chain. It passes the offline validator, projects to deterministic Cypher, and loads idempotently into Neo4j (`tests/test_document_identifiers.py`).
- Resolve turned noise-robust: `resolve_skos` gained a normalization layer (`normalize()` — language-tag strip, NFKC full→half-width folding, a small explicit traditional→simplified table, ASCII case-folding, whitespace collapse) plus an ambiguity-preserving token-containment resolver `resolve_tokens()`. Exact-match stays first and all hits are returned; nothing is guessed.
- Closed the remaining loop gaps in the four foundation layers: unknown entity fields now hard-fail projection (no silent pass-through); duplicate entity ids are rejected off-line; id-uniqueness constraints are single-sourced (`src/neo4j_constraints.py`), fixing a projector/generator name divergence; R2/R3 gained online negative-parity cases; a node-level rule R5 mirrors the vocabulary-binding invariant (controlled-class `conceptRef` must anchor in `VOCAB_BASE`); the feed-type/feed-unit pairing is single-sourced (`src/feed_units.py`) across the off-line validator and R4; and the `concept_ref` URL patterns are now derived from `VOCAB_BASE`, leaving no raw namespace literal in the contract.
- Changes NOT made here (identified, left for a follow-up decision): nothing blocking — namespace value, token-containment breadth (full simplified-traditional conversion), and scale are the remaining engineering tail.

## [1.4] - Vocabulary-enforced semantic alignment

- Closed the gap between the controlled SKOS vocabularies and instance validation: the controlled classes `ToolType` / `ProcessMethod` / `MaterialClass` now require a `concept_ref` field that must point at a real concept in their bound scheme (auto-generated into JSON Schema + SHACL pattern, and enforced by the application validator).
- Added `src/resolve_skos.py`, a vocabulary-aware normalization layer that resolves any canonical label or manufacturer alias ("ISO车削", "整体硬质合金铣刀") back to the stable concept URI, and surfaces cross-scheme/cross-branch ambiguity for human review instead of guessing.
- Added `skos:scopeNote` provenance to every cross-manufacturer alignment decision so normalization is auditable; ambiguous terms are reported (advisory) by `scripts/validate_skos.py`, which now also fails on any unresolved `concept_ref` in examples.
- Extended the regression suite with `tests/test_semantic_alignment.py` (resolver, validator enforcement, generated-schema binding checks).
- Documented the "controlled vocabulary is the value-space" principle and the `resolve_skos` normalization entry point in the READMEs.
- Polished the READMEs and design reports to high-standard OSS shape: badge strip, table of contents, tech-stack and roadmap sections, Mermaid diagrams for the architecture, ontology hierarchy, graph model and normalization flow, and corrected stale version/verification figures. The personal origin narrative was relocated to `docs/origin.md` so the technical docs stay concise.

## [1.3] - Relationship rules and open-source baseline

- Expanded the SKOS controlled vocabularies into the five thesis taxonomy trees (tools, processes, materials, manufacturers, cutting parameters) with `skos:broader` hierarchy and cross-manufacturer `skos:altLabel` aliases.
- Added relationship-level SHACL rules in `shapes/relation-shapes.ttl` (evidence traceability, insert/holder mounting contract, recommended-speed range, feed unit consistency).
- Added `feed_type`/`feed_unit` consistency checks to the application validator (`src/validator.py`).
- Reintroduced the regression test suite under `tests/` with lightweight and RDF/SKOS/SHACL groups, plus a `scripts/validate_skos.py` vocabulary check.
- Added MIT license, `.gitignore` and a GitHub Actions CI workflow (generate → verify → pytest → drift check).
- Documented `RecommendationRecord` as an aggregate view (not an OWL class) to resolve registry/schema source-of-truth confusion.

## [1.2] - Validation and generation baseline

- Added repeatable generation of JSON Schema, SHACL field shapes and Neo4j constraints.
- Added recorded identifier fixtures and offline cross-layer consistency tests.
- Added positive and negative SHACL cases and regression tests.
- Removed an ambiguous shared `status` domain responsible for incorrect RDFS type inference.
- Documented unsupported validation boundaries and deployment prerequisites.
- Expanded bilingual open-source-style documentation without personal or educational information.

## [1.1] - Field contract baseline

- Introduced a centralized field registry, mapped property labels, generated schemas and validation utilities.

## [1.0] - Ontology baseline

- Defined initial OWL vocabulary, SKOS taxonomies, graph mapping, and basic example fixtures.

## 中文说明

- **v1.4.5：** 开源就绪度基线（不改变校验行为）：新增 `pyproject.toml`（PEP 621 元数据、依赖区间、可选依赖 `neo4j`/`dev`、pytest 配置，`pip install -e .` 可用）；CI 升级为 Python 3.10/3.11/3.12 矩阵；README 徽章改为动态 CI 徽章（原手写"tests: 69 passing"数字早已失真）；新增 issue/PR 模板（含"生成物是否与权威源同步"预检与匿名化数据要求）；新增 `CITATION.cff`（DOI 为占位符）；中文设计报告更名为 `docs/design-report.zh-CN.md`；新增 `scripts/generate_vocab_doc.py` 与自动生成的 `docs/vocabulary.md` 双语词表浏览页（生成器暴露出切削速度/进给量/切削深度三个概念缺 `skos:broader` 链接，已补挂到工艺参数分支）；打首个可引用 tag `v1.4.4`。
- **v1.4.2：** 四层测试（单元/模块/系统/用户完整性，含 Neo4j 在线运行）发现并修复的跨层校验缺陷：修复 `validate_recommendation` 的 RefResolver store 键位（此前离线必失败并回退网络抓取占位命名空间）；修复 `examples/example.ttl` 的 `conceptRef` 写法（IRI→字符串字面量，与契约/JSON摄取路径一致）；`pilot/load_neo4j.py` 改为自含式载入（先删自身 id 再 MERGE，任意载入顺序幂等，跨数据集 id 复用不再 ConstraintError）；`src/` 全部写文件显式 `encoding='utf-8'`（修复中文 Windows 下 verification.json 变 GBK）；新增 RecommendationRecord 与跨数据集载入顺序回归测试；文档数字同步（398 项离线检查、69 项回归测试、5 条在线关系规则）。
- **v1.4：** 打通「SKOS受控词表 ↔ 实例校验」闭环：受控类 ToolType/ProcessMethod/MaterialClass 现必须携带 `concept_ref` 指向其绑定词表的真实概念（自动落入 JSON Schema/SHACL 并由应用校验强制）；新增 `src/resolve_skos.py` 归一化层，将厂商别名（ISO车削、整体硬质合金铣刀）还原为规范概念 URI，并把跨词表/跨分支歧义显式暴露给人工复核而非擅自猜测；为每条跨厂商对齐补 `skos:scopeNote` 溯源；`validate_skos` 新增「未解析 concept_ref 即失败」与「歧义词表项告警」；新增语义对齐回归测试。
- **v1.3：** 将SKOS词表扩展为论文中的五棵分类树并加入跨厂商别名；新增关系级SHACL规则与进给单位一致性校验；补回回归测试与SKOS校验脚本；加入MIT许可证、.gitignore与CI；并明确RecommendationRecord为聚合视图而非OWL类。
- **v1.2：** 增加约束生成器、跨层静态与SHACL测试、文档型号样本、错误推理修复和中英文项目文档。
- **v1.1：** 引入字段约束注册表及Schema校验工具。
- **v1.0：** 建立OWL本体、SKOS术语和初始图谱映射。
