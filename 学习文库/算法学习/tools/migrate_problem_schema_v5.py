#!/usr/bin/env python3
"""Split schema-v4 problem records into official facts and local curation.

The migration is intentionally offline and deterministic. It never refetches
LeetCode data and refuses unknown fields so a schema change cannot silently
drop content.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = REPO_ROOT / "学习文库" / "算法学习" / "problems.json"

OFFICIAL_FIELDS = (
    "id",
    "slug",
    "titleCn",
    "titleEn",
    "difficulty",
    "translatedContentHtml",
    "descriptionHtml",
    "constraintsHtml",
    "officialExamples",
    "constraints",
    "advancedHtml",
    "complexity",
    "officialTags",
    "signature",
    "javaTemplate",
    "exampleTestcases",
    "officialHints",
    "sourceUrl",
    "sourceCheckedAt",
    "sourceContentSha256",
    "sourceFactsSha256",
    "sourceSectionHashes",
)

LOCAL_FIELDS = (
    "relativePath",
    "primaryPattern",
    "curation",
)

TOP_LEVEL_FIELDS = {
    "schemaVersion",
    "generatedAt",
    "source",
    "problems",
}

CURATION_FIELDS = {
    "hot100",
    "localSolution",
    "systemForms",
}

LOCAL_SOLUTION_FIELDS = {
    "relativePath",
    "primaryPattern",
}

SYSTEM_FORM_FIELDS = {
    "primary",
    "related",
}


class MigrationError(RuntimeError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise MigrationError(f"{path}: file does not exist") from exc
    except json.JSONDecodeError as exc:
        raise MigrationError(f"{path}: invalid JSON: {exc}") from exc
    if not isinstance(payload, dict):
        raise MigrationError(f"{path}: top level must be an object")
    return payload


def require_exact_keys(
    value: dict[str, Any],
    allowed: set[str],
    context: str,
) -> None:
    unknown = sorted(set(value) - allowed)
    if unknown:
        raise MigrationError(f"{context}: unknown fields: {', '.join(unknown)}")


def validate_v4(payload: dict[str, Any]) -> list[dict[str, Any]]:
    require_exact_keys(payload, TOP_LEVEL_FIELDS, "problems.json")
    if payload.get("schemaVersion") != 4:
        raise MigrationError(
            "problems.json: expected schemaVersion 4, "
            f"found {payload.get('schemaVersion')!r}"
        )
    problems = payload.get("problems")
    if not isinstance(problems, list) or not problems:
        raise MigrationError("problems.json: problems must be a non-empty array")

    seen_ids: set[int] = set()
    for index, problem in enumerate(problems):
        context = f"problems[{index}]"
        if not isinstance(problem, dict):
            raise MigrationError(f"{context}: must be an object")
        require_exact_keys(
            problem,
            set(OFFICIAL_FIELDS) | set(LOCAL_FIELDS),
            context,
        )
        all_fields = set(OFFICIAL_FIELDS) | set(LOCAL_FIELDS)
        missing = sorted(all_fields - set(problem))
        if missing:
            raise MigrationError(f"{context}: missing fields: {', '.join(missing)}")

        problem_id = problem.get("id")
        if not isinstance(problem_id, int):
            raise MigrationError(f"{context}: id must be an integer")
        if problem_id in seen_ids:
            raise MigrationError(f"{context}: duplicate id {problem_id}")
        seen_ids.add(problem_id)

        curation = problem.get("curation")
        if not isinstance(curation, dict):
            raise MigrationError(f"{context}: curation must be an object")
        require_exact_keys(curation, CURATION_FIELDS, f"{context}.curation")
        missing_curation = sorted(CURATION_FIELDS - set(curation))
        if missing_curation:
            raise MigrationError(
                f"{context}.curation: missing fields: "
                f"{', '.join(missing_curation)}"
            )

        local_solution = curation.get("localSolution")
        if local_solution is not None:
            if not isinstance(local_solution, dict):
                raise MigrationError(
                    f"{context}.curation.localSolution: must be an object or null"
                )
            require_exact_keys(
                local_solution,
                LOCAL_SOLUTION_FIELDS,
                f"{context}.curation.localSolution",
            )

        system_forms = curation.get("systemForms")
        if not isinstance(system_forms, dict):
            raise MigrationError(
                f"{context}.curation.systemForms: must be an object"
            )
        require_exact_keys(
            system_forms,
            SYSTEM_FORM_FIELDS,
            f"{context}.curation.systemForms",
        )

    return problems


def migrate_problem(problem: dict[str, Any]) -> dict[str, Any]:
    official_problem = {
        field: copy.deepcopy(problem[field]) for field in OFFICIAL_FIELDS
    }
    curation = problem["curation"]
    local_solution = copy.deepcopy(curation.get("localSolution"))
    if local_solution is None and (
        problem.get("relativePath") is not None
        or problem.get("primaryPattern") is not None
    ):
        local_solution = {
            "relativePath": problem.get("relativePath"),
            "primaryPattern": problem.get("primaryPattern"),
        }

    local_curation = {
        "relativePath": problem.get("relativePath"),
        "primaryPattern": problem.get("primaryPattern"),
        "hot100": copy.deepcopy(curation.get("hot100")),
        "localSolution": local_solution,
        "systemForms": copy.deepcopy(curation.get("systemForms")),
    }
    return {
        "officialProblem": official_problem,
        "localCuration": local_curation,
    }


def compare_migration(
    before: list[dict[str, Any]],
    after: list[dict[str, Any]],
) -> dict[str, Any]:
    if len(before) != len(after):
        raise MigrationError(
            f"migration changed problem count: {len(before)} -> {len(after)}"
        )

    before_by_id = {problem["id"]: problem for problem in before}
    after_by_id = {
        item["officialProblem"]["id"]: item for item in after
    }
    if set(before_by_id) != set(after_by_id):
        missing = sorted(set(before_by_id) - set(after_by_id))
        added = sorted(set(after_by_id) - set(before_by_id))
        raise MigrationError(
            f"migration changed problem ids; missing={missing}, added={added}"
        )

    content_hashes: dict[str, str] = {}
    fact_hashes: dict[str, str] = {}
    for problem_id in sorted(before_by_id):
        old = before_by_id[problem_id]
        new = after_by_id[problem_id]
        official = new["officialProblem"]
        local = new["localCuration"]

        for field in OFFICIAL_FIELDS:
            if old[field] != official[field]:
                raise MigrationError(
                    f"problem {problem_id}: official field changed: {field}"
                )

        if old["relativePath"] != local["relativePath"]:
            raise MigrationError(
                f"problem {problem_id}: relativePath changed during migration"
            )
        if old["primaryPattern"] != local["primaryPattern"]:
            raise MigrationError(
                f"problem {problem_id}: primaryPattern changed during migration"
            )
        if old["curation"]["hot100"] != local["hot100"]:
            raise MigrationError(
                f"problem {problem_id}: hot100 curation changed during migration"
            )
        if old["curation"]["systemForms"] != local["systemForms"]:
            raise MigrationError(
                f"problem {problem_id}: systemForms changed during migration"
            )

        old_local_solution = old["curation"]["localSolution"]
        if old_local_solution is not None:
            if old_local_solution != local["localSolution"]:
                raise MigrationError(
                    f"problem {problem_id}: localSolution changed during migration"
                )
        elif local["localSolution"] is not None:
            expected = {
                "relativePath": old["relativePath"],
                "primaryPattern": old["primaryPattern"],
            }
            if local["localSolution"] != expected:
                raise MigrationError(
                    f"problem {problem_id}: reconstructed localSolution is invalid"
                )

        if official["sourceContentSha256"] != old["sourceContentSha256"]:
            raise MigrationError(
                f"problem {problem_id}: sourceContentSha256 changed"
            )
        if official["sourceFactsSha256"] != old["sourceFactsSha256"]:
            raise MigrationError(
                f"problem {problem_id}: sourceFactsSha256 changed"
            )
        content_hashes[str(problem_id)] = official["sourceContentSha256"]
        fact_hashes[str(problem_id)] = official["sourceFactsSha256"]

    return {
        "problemCount": len(after),
        "officialFieldCount": sum(
            len(item["officialProblem"]) for item in after
        ),
        "localFieldCount": sum(len(item["localCuration"]) for item in after),
        "localSolutionCount": sum(
            bool(item["localCuration"]["localSolution"]) for item in after
        ),
        "hot100Count": sum(
            bool(item["localCuration"]["hot100"]) for item in after
        ),
        "sourceContentHashes": content_hashes,
        "sourceFactsHashes": fact_hashes,
    }


def migrate(payload: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = validate_v4(payload)
    migrated_problems = [migrate_problem(problem) for problem in problems]
    report = compare_migration(problems, migrated_problems)
    migrated = {
        "schemaVersion": 5,
        "generatedAt": payload.get("generatedAt"),
        "source": copy.deepcopy(payload.get("source")),
        "migration": {
            "fromSchemaVersion": 4,
            "toSchemaVersion": 5,
            "mode": "offline-field-split",
            "problemCount": report["problemCount"],
            "contentHashesPreserved": True,
            "factHashesPreserved": True,
        },
        "problems": migrated_problems,
    }
    return migrated, report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help=f"schema-v4 source (default: {DEFAULT_INPUT})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write schema-v5 JSON to this path",
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="write the output path; without this flag only validate and report",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        payload = load_json(args.input.resolve())
        migrated, report = migrate(payload)
        if args.write:
            if args.output is None:
                raise MigrationError("--write requires --output")
            output = args.output.resolve()
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(
                json.dumps(migrated, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            print(f"Wrote schema-v5 problems to {output}")
        else:
            print("Schema-v5 migration validated; no files written.")
        print(
            "Verified "
            f"{report['problemCount']} problems, "
            f"{report['officialFieldCount']} official fields, "
            f"{report['localFieldCount']} local fields, "
            f"{report['localSolutionCount']} local solutions, "
            f"{report['hot100Count']} Hot 100 entries."
        )
        print("All source content hashes and source fact hashes preserved.")
        return 0
    except MigrationError as exc:
        print(f"Migration failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
