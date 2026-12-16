"""Four-level test pass (unit / module / system / acceptance) regression pins.

Each test pins a production defect found by the four-level pass:
- null / non-scalar property values must not reach the graph as literals
- NaN / Infinity must be rejected by the application validator
- an unknown class name must produce a readable error, not a bare KeyError
- the pilot loader must honor an explicit catalog path (no silent default)
"""
import json
from pathlib import Path

import pytest

from pilot.project_to_cypher import _esc, project_to_cypher
from src.validator import validate_entity

ROOT = Path(__file__).resolve().parents[1]


# --- D1: null / non-scalar property values -------------------------------
def test_esc_none_is_rejected_not_stringified():
    with pytest.raises(ValueError, match="null"):
        _esc(None)


def test_esc_non_finite_number_is_rejected():
    with pytest.raises(ValueError, match="non-finite"):
        _esc(float("nan"))
    with pytest.raises(ValueError, match="non-finite"):
        _esc(float("inf"))


def test_esc_non_scalar_is_rejected():
    with pytest.raises(ValueError, match="non-scalar"):
        _esc(["a", "b"])


def test_projector_rejects_null_entity_field():
    reg, mapping = _mapping()
    data = {"entities": [{"type": "Manufacturer", "id": "M-N", "name": None}],
            "relationships": []}
    with pytest.raises(ValueError, match="null"):
        project_to_cypher(data, reg, mapping)


# --- D2: NaN / Infinity must not pass the application validator ----------
def test_nan_and_infinity_rejected_by_validator():
    errs = validate_entity("CuttingParam", {
        "id": "X", "name": "n",
        "vc_min": float("nan"), "vc_max": float("inf"),
    })
    assert any("vc_min" in e and "finite" in e for e in errs)
    assert any("vc_max" in e and "finite" in e for e in errs)


def test_nan_does_not_disable_min_max_ordering_check():
    # NaN previously made `vc_min > vc_max` evaluate False, silently passing.
    errs = validate_entity("CuttingParam", {
        "id": "X", "name": "n", "vc_min": 300.0, "vc_max": 100.0,
        "vc_recommended": float("nan"),
    })
    assert any("vc_min must not exceed vc_max" in e for e in errs)
    assert any("vc_recommended" in e and "finite" in e for e in errs)


# --- D5: unknown class name error quality --------------------------------
def test_unknown_class_gives_readable_error():
    errs = validate_entity("Toool", {"id": "X", "name": "n"})
    assert errs and "unknown entity class" in errs[0]


# --- D3: pilot loader honors an explicit catalog path --------------------
def test_loader_loads_the_requested_catalog(tmp_path):
    pytest.importorskip("neo4j")
    import neo4j
    if not hasattr(neo4j, "GraphDatabase"):
        pytest.skip("neo4j driver not installed (repo neo4j/ dir shadows the name)")
    from pilot.load_neo4j import main as load_main
    doc = ROOT / "examples" / "document-anchored-tool-identifiers.json"
    # pass the doc-anchored sample explicitly: rc 0, and its provenance
    # recommendation (REC-001) must be present afterwards
    assert load_main(str(doc)) == 0
    from neo4j import GraphDatabase
    from pilot.load_neo4j import URI, AUTH
    with GraphDatabase.driver(URI, auth=AUTH) as d:
        with d.session() as s:
            found = s.run(
                "MATCH (r:CuttingRecommendation {id:'REC-001'}) RETURN count(r) AS c"
            ).single()["c"]
    assert found == 1, "explicitly requested catalog must actually be loaded"


# --- O1: regeneration over a hand-edited artifact must warn, not be silent ---
def test_verify_warns_when_regeneration_changes_artifact(capsys, monkeypatch):
    pytest.importorskip("rdflib")
    pytest.importorskip("pyshacl")
    import json as _json
    schema_path = ROOT / "schemas" / "Holder.schema.json"
    original = schema_path.read_text(encoding="utf-8")
    s = _json.loads(original)
    s["description"] = "hand-edit drift marker"
    schema_path.write_text(_json.dumps(s, indent=2), encoding="utf-8")
    try:
        from src.verify_consistency import test_all
        test_all()  # regenerates over the edit; must warn, exit code unchanged
    finally:
        schema_path.write_text(original, encoding="utf-8")
    out = capsys.readouterr().out
    assert "WARNING" in out and "Holder.schema.json" in out


def _mapping():
    from pilot.validate_catalog import load_mapping
    return load_mapping()
