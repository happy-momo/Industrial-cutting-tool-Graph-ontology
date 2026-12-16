"""Cross-dataset load order against the live Neo4j (pilot URI).

The toy catalog and the document-anchored sample both use id DOC-001 with
different node types (SourceDocument vs Insert). Both project onto the shared
:Entity id-uniqueness constraint, so load_neo4j must pre-delete its own
dataset ids to stay idempotent regardless of load order; otherwise the MERGE
raises a ConstraintError and leaves a partially loaded graph.
"""
import json
from pathlib import Path

import pytest

from pilot.load_neo4j import main as load_main

ROOT = Path(__file__).resolve().parents[1]

from pilot.neo4j_config import BOLT_URI as URI, AUTH

TOY = ROOT / "pilot" / "toy-catalog.json"
DOC = ROOT / "examples" / "document-anchored-tool-identifiers.json"

# The generated neo4j/ constraint directory at the repo root shadows the real
# `neo4j` driver package when the driver is not installed (bare `import neo4j`
# resolves to that nameless namespace package). Import lazily from inside the
# fixture so DB-less environments (CI) skip cleanly instead of erroring.
GraphDatabase = None


@pytest.fixture(scope="module")
def driver():
    global GraphDatabase
    try:
        import neo4j  # may resolve to the shadowing namespace package
        if not hasattr(neo4j, "GraphDatabase"):
            raise ImportError("the neo4j driver is not installed")
        GraphDatabase = neo4j.GraphDatabase
        d = GraphDatabase.driver(URI, auth=AUTH)
        d.verify_connectivity()
    except Exception:
        pytest.skip("neo4j driver not installed or server not reachable; online load-order test skipped")
        return None
    yield d
    d.close()


def _counts(d):
    with d.session() as s:
        n = s.run("MATCH (n) RETURN count(n) AS c").single()["c"]
        r = s.run("MATCH ()-[e]->() RETURN count(e) AS c").single()["c"]
    return n, r


def _toy_doc001_labels(d):
    with d.session() as s:
        return [tuple(r["labels"]) for r in
                s.run("MATCH (n {id:'DOC-001'}) RETURN labels(n) AS labels")]


def test_load_order_toy_then_doc_is_idempotent(driver):
    """toy-catalog first, then the doc-anchored sample: both must succeed and
    the second load must fully replace the shared-id node (no ConstraintError)."""
    assert load_main(str(TOY)) == 0          # 12 nodes / 13 rels
    assert load_main(str(DOC)) == 0          # doc sample overwrites DOC-001
    labels = _toy_doc001_labels(driver)
    assert all("Insert" in labs for labs in labels)
    assert all("SourceDocument" not in labs for labs in labels)  # toy's DOC-001 replaced


def test_load_order_doc_then_toy_is_idempotent(driver):
    """The mirrored order (previously crashing with ConstraintError):
    doc sample first, then toy-catalog must succeed cleanly."""
    assert load_main(str(DOC)) == 0
    assert load_main(str(TOY)) == 0
    labels = _toy_doc001_labels(driver)
    assert all("SourceDocument" in labs for labs in labels)
    assert all("Insert" not in labs for labs in labels)          # doc's DOC-001 replaced


def test_repeat_load_does_not_grow_graph(driver):
    assert load_main(str(TOY)) == 0
    n1, r1 = _counts(driver)
    assert load_main(str(TOY)) == 0
    n2, r2 = _counts(driver)
    assert (n2, r2) == (n1, r1), "self-contained load must be idempotent"
