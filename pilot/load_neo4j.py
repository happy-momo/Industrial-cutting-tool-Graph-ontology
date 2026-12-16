"""Load the toy catalog into a running Neo4j (Docker) via the neo4j driver."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from pilot.project_to_cypher import project_to_cypher
from pilot.validate_catalog import load_mapping, validate_catalog
from pilot.neo4j_config import BOLT_URI as URI, AUTH  # re-exported for tests

# The neo4j driver is an OPTIONAL dependency (pyproject `[neo4j]` extra) and
# must not be imported at module top level: the generated neo4j/ constraint
# directory at the repo root shadows the real package when the driver is not
# installed (bare `import neo4j` resolves to a nameless namespace package),
# which broke test collection on DB-less environments (CI). The driver is
# imported inside main() instead. Offline users (validation/projection only)
# never need it.
GraphDatabase = None  # bound lazily inside main(); kept for the re-export path


def _driver_class():
    global GraphDatabase
    import neo4j  # may resolve to the shadowing namespace package
    if not hasattr(neo4j, "GraphDatabase"):
        raise ImportError(
            "the neo4j driver is not installed — install it with "
            "`pip install 'cutting-tool-ontology[neo4j]'` or `pip install neo4j`"
        )
    GraphDatabase = neo4j.GraphDatabase
    return GraphDatabase

ROOT = Path(__file__).resolve().parents[1]


def main(data_path: str | None = None) -> int:
    # CLI position argument wins (python -m pilot.load_neo4j <catalog.json>);
    # previously an argument was silently ignored and the default toy catalog
    # was loaded instead — reporting success for data the user never supplied.
    if data_path is None:
        argv = [a for a in sys.argv[1:] if a != "--help"]
        if len(argv) > 1 or "--help" in sys.argv[1:]:
            print("usage: python -m pilot.load_neo4j [catalog.json]")
            return 2
        data_path = argv[0] if argv else str(ROOT / "pilot/toy-catalog.json")
    data = json.loads(Path(data_path).read_text(encoding="utf-8"))
    reg, mapping = load_mapping()
    ok, errors = validate_catalog(data)
    if not ok:
        print("\n".join(errors))
        return 1
    cypher = project_to_cypher(data, reg, mapping)
    GraphDatabase = _driver_class()
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
        driver.verify_connectivity()
        # Self-contained load: drop THIS dataset's ids first. Two different
        # datasets may reuse an id string with different node types (the
        # toy-catalog DOC-001 is a SourceDocument while the document-anchored
        # sample's DOC-001 is an Insert); both project onto the shared :Entity
        # id-uniqueness constraint, so a stale node from an earlier load turns
        # the MERGE into a ConstraintError and leaves a partially loaded graph.
        ids = [e["id"] for e in data.get("entities", [])]
        with driver.session() as s:
            s.run("UNWIND $ids AS id MATCH (n {id: id}) DETACH DELETE n", ids=ids)
        with driver.session() as s:
            for stmt in [l for l in cypher.splitlines() if l.strip() and not l.startswith("//")]:
                s.run(stmt)  # idempotent MERGE / CREATE CONSTRAINT IF NOT EXISTS
            nodes = s.run("MATCH (n) RETURN count(n) AS c").single()["c"]
            rels = s.run("MATCH ()-[r]->() RETURN count(r) AS c").single()["c"]
            print(f"LOADED: {nodes} nodes, {rels} relationships")
        # Record-type relationship-invariant check on the loaded graph (non-blocking).
        from pilot.neo4j_rules import run_rules, all_pass
        rule_results = run_rules(driver)
        if all_pass(rule_results):
            print(f"RULES: all {len(rule_results)} relationship invariants honored")
        else:
            for r in rule_results:
                if r["violations"]:
                    print("RULES-FAIL: {} violations: {}".format(
                        r["id"], [dict(v) for v in r["violations"]]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())