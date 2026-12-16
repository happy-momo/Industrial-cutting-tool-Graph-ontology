"""Run the online relationship rules against the loaded Neo4j graph.

Exit code: 0 if all rules pass; 1 if any violation is found (for CI/audit use).
"""
from __future__ import annotations
import sys

from pilot.neo4j_rules import run_rules, all_pass
from pilot.neo4j_config import BOLT_URI as URI, AUTH

# The neo4j driver is an OPTIONAL dependency; the generated neo4j/ constraint
# directory at the repo root shadows the real package when it is not installed.
# Import lazily so the failure is a readable hint instead of "unknown location".
GraphDatabase = None


def _driver_class():
    global GraphDatabase
    import neo4j
    if not hasattr(neo4j, "GraphDatabase"):
        raise ImportError(
            "the neo4j driver is not installed — install it with "
            "`pip install 'cutting-tool-ontology[neo4j]'` or `pip install neo4j`"
        )
    GraphDatabase = neo4j.GraphDatabase
    return GraphDatabase


def main(argv: list[str] | None = None) -> int:
    _ = list(argv if argv is not None else sys.argv[1:])
    _driver_class()
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
        driver.verify_connectivity()
        results = run_rules(driver)
    ok = all_pass(results)
    for r in results:
        status = "PASS" if not r["violations"] else f"FAIL ({len(r['violations'])})"
        print(f"[{status}] {r['id']} {r['name']}  [shacl: {r['shacl_ref']}]")
        for v in r["violations"]:
            print(f"         violation: {v}")
    print("ALL_RULES_PASS" if ok else "RULE_VIOLATIONS")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())