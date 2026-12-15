"""RecommendationRecord aggregate-view validation.

The shipped example previously failed validate_recommendation: the record
schema carries an $id while the class schemas do not, so the resolver store
keyed by $id alone missed every relative $ref and fell back to a remote fetch
of the placeholder example.org namespace (which fails offline). These tests
pin the fixed store keying (filename AND $id-joined URL) at the user entry:
`python -m scripts.validate` must pass offline.
"""
import json
from pathlib import Path

from src.validator import validate_recommendation

ROOT = Path(__file__).resolve().parents[1]


def _record():
    return json.loads((ROOT / "examples" / "RecommendationRecord.json").read_text(encoding="utf-8"))


def test_shipped_example_is_valid_offline():
    """The user-facing quick-start example must validate without any network."""
    assert not validate_recommendation(_record())


def test_scope_link_mismatch_rejected():
    rec = _record()
    rec["links"].pop("tool_id")  # scope_type=tool requires links.tool_id
    errors = validate_recommendation(rec)
    assert errors, "tool-scoped record without tool_id must be rejected"
    assert any("scope target links mismatch" in e or "required property" in e for e in errors)


def test_extra_link_beyond_scope_rejected():
    rec = _record()
    rec["links"]["series_id"] = "S-EXTRA"  # tool scope does not allow series_id
    errors = validate_recommendation(rec)
    assert "scope target links mismatch" in errors


def test_missing_material_target_rejected():
    rec = _record()
    rec["links"].pop("material_class_id")
    errors = validate_recommendation(rec)
    assert "missing material target" in errors


def test_series_grade_scope_requires_both_links():
    rec = _record()
    rec["recommendation"]["scope_type"] = "series_grade"
    rec["links"]["tool_id"] = rec["links"].pop("tool_id") if "tool_id" in rec["links"] else "T-X"
    rec["links"]["series_id"] = "S-X"
    rec["links"]["grade_id"] = "G-X"
    errors = validate_recommendation(rec)
    assert "scope target links mismatch" in errors  # tool_id present but not allowed


def test_user_entry_script_validate_passes():
    """python -m scripts.validate (the README-adjacent user entry) must succeed."""
    import subprocess
    import sys
    proc = subprocess.run(
        [sys.executable, "-m", "scripts.validate"],
        capture_output=True, text=True, cwd=str(ROOT), timeout=120,
    )
    assert proc.returncode == 0, f"scripts.validate failed:\n{proc.stdout}\n{proc.stderr}"
    assert "PASS" in proc.stdout
