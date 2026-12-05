"""
The puzzle YAML contract: every fixture spec, and the shape the OCR writes,
must match puzzle.schema.json, which mathdoku-interactive-solver reads too.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).parent.parent
FIXTURES_DIR = Path(__file__).parent / "fixtures"
SCHEMA_PATH = ROOT / "puzzle.schema.json"
CANONICAL_ID = "https://raw.githubusercontent.com/mnaoumov/mathdoku-ocr/main/puzzle.schema.json"


def load_validator() -> Draft202012Validator:
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        schema = json.load(f)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


VALIDATOR = load_validator()


def schema_errors(spec: object) -> list[str]:
    """Return every schema violation in spec, one readable line each."""
    return [
        f"{'/'.join(str(p) for p in e.absolute_path) or '<root>'}: {e.message}"
        for e in VALIDATOR.iter_errors(spec)
    ]


def test_schema_id_is_canonical() -> None:
    assert VALIDATOR.schema["$id"] == CANONICAL_ID


@pytest.mark.parametrize(
    "yaml_path",
    sorted(FIXTURES_DIR.glob("*.yaml")),
    ids=lambda p: p.stem,
)
def test_fixture_matches_schema(yaml_path: Path) -> None:
    with open(yaml_path, encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    assert schema_errors(spec) == []


def test_schema_rejects_bad_specs() -> None:
    assert schema_errors({"size": 4}) != []
    assert schema_errors({"size": 10, "cages": [{"cells": ["A1"], "value": 1}]}) != []
    assert schema_errors({"size": 4, "cages": [{"cells": ["Z9"], "value": 1}]}) != []
    assert schema_errors({"size": 4, "cages": [{"cells": ["A1", "B1"], "value": 3, "op": "%"}]}) != []
    assert schema_errors({"size": 4, "cages": [{"cells": ["A1"], "value": 1}], "extra": 1}) != []
    assert schema_errors({"size": 4, "difficulty": "?", "hasOperators": False, "cages": [{"cells": ["A1"], "value": 1}]}) == []
