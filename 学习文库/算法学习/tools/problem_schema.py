#!/usr/bin/env python3
"""Shared access rules for the schema-v5 problem bank."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator


SCHEMA_VERSION = 5


class ProblemSchemaError(ValueError):
    """Raised when a problem-bank record does not follow schema v5."""


def load_problem_bank(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ProblemSchemaError(f"{path}: top level must be an object")
    if payload.get("schemaVersion") != SCHEMA_VERSION:
        raise ProblemSchemaError(
            f"{path}: expected schemaVersion {SCHEMA_VERSION}, "
            f"found {payload.get('schemaVersion')!r}"
        )
    return payload


def iter_problem_records(
    payload: dict[str, Any],
) -> Iterator[tuple[dict[str, Any], dict[str, Any]]]:
    if payload.get("schemaVersion") != SCHEMA_VERSION:
        raise ProblemSchemaError(
            f"expected schemaVersion {SCHEMA_VERSION}, "
            f"found {payload.get('schemaVersion')!r}"
        )
    records = payload.get("problems")
    if not isinstance(records, list):
        raise ProblemSchemaError("problems must be an array")
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ProblemSchemaError(f"problems[{index}] must be an object")
        unknown = sorted(set(record) - {"officialProblem", "localCuration"})
        if unknown:
            raise ProblemSchemaError(
                f"problems[{index}] has unknown fields: {', '.join(unknown)}"
            )
        official = record.get("officialProblem")
        local = record.get("localCuration")
        if not isinstance(official, dict):
            raise ProblemSchemaError(
                f"problems[{index}] is missing officialProblem"
            )
        if not isinstance(local, dict):
            raise ProblemSchemaError(
                f"problems[{index}] is missing localCuration"
            )
        yield official, local


def flatten_record(record: dict[str, Any]) -> dict[str, Any]:
    """Return the former schema-v4 shape for read-only legacy tools."""
    official = record.get("officialProblem")
    local = record.get("localCuration")
    if not isinstance(official, dict) or not isinstance(local, dict):
        raise ProblemSchemaError(
            "record must contain officialProblem and localCuration"
        )
    return {
        **official,
        **local,
        "curation": {
            "hot100": local.get("hot100"),
            "localSolution": local.get("localSolution"),
            "systemForms": local.get("systemForms"),
        },
    }


def flatten_problem_bank(payload: dict[str, Any]) -> dict[str, Any]:
    """Return a schema-v4-shaped read-only view of a schema-v5 bank."""
    iter_problem_records(payload)
    return {
        **payload,
        "problems": [flatten_record(record) for record in payload["problems"]],
    }
