<!--
  Review note for maintainers and contributors:
  Changes to validation behavior must land in the sources of truth
  (contract/field-registry.yaml, mappings/ontology-neo4j.yaml, ontology/,
  vocabulary/) — never by hand-editing generated artifacts under schemas/,
  neo4j/ or shapes/generated-shapes.ttl. If generated files appear in this PR
  they must be the output of `python -m src.generate_constraints`, not edits.
-->

## What does this PR change?

<!-- area: ontology / vocabularies / registry / mapping / pilot / docs / tests -->

## Motivation and context

<!-- Link the issue ("Fixes #123"). If there is no issue, explain why the change is needed. -->

## Checklist

- [ ] Generated artifacts (schemas/, neo4j/, shapes/generated-shapes.ttl) were regenerated via `python -m src.generate_constraints` — not hand-edited
- [ ] `python -m src.verify_consistency` passes (398 offline checks, no drift)
- [ ] `python -m scripts.validate_skos` passes (all `concept_ref`s resolve; no new ambiguity without `skos:scopeNote`)
- [ ] `python -m pytest tests/` passes — new behavior has a test pinning it
- [ ] If a new controlled concept/alias was added: it lives in `vocabulary/*.ttl` with provenance (`skos:scopeNote` for cross-manufacturer alignments)
- [ ] No personal, student, university, or confidential company information in code, docs, examples, or test data (per CONTRIBUTING.md)
- [ ] READMEs (EN + zh-CN) updated if behavior, numbers, or usage changed
