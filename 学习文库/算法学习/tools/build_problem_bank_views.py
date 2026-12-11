#!/usr/bin/env python3
"""Project Hot 100 and multi-form views from the curation source and fact bank."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from problem_schema import (
    SCHEMA_VERSION,
    iter_problem_records,
    load_problem_bank,
)


REPO_ROOT = Path(__file__).resolve().parents[3]
LIBRARY_ROOT = REPO_ROOT / "学习文库" / "算法学习"
CURATION_PATH = LIBRARY_ROOT / "problem-curation.json"
FACT_BANK_PATH = LIBRARY_ROOT / "problems.json"
OUTPUT_PATH = LIBRARY_ROOT / "problem-bank-views.json"

EXPECTED_PROBLEM_COUNT = 111
EXPECTED_HOT100_COUNT = 100
EXPECTED_PRESERVED_COUNT = 11


def fail(message: str) -> None:
    raise ValueError(message)


def load_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        fail(f"{path} must contain a JSON object")
    return payload


def normalized_ids(values: Any, label: str) -> list[int]:
    if not isinstance(values, list):
        fail(f"{label} must be an array")
    result: list[int] = []
    for value in values:
        if isinstance(value, bool):
            fail(f"{label} contains a boolean")
        try:
            problem_id = int(value)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{label} contains an invalid id: {value!r}") from exc
        result.append(problem_id)
    if len(result) != len(set(result)):
        fail(f"{label} contains duplicate ids")
    return result


def validate_system_forms(
    forms: Any,
    fact_ids: set[int],
    checked_at: str,
) -> list[dict[str, Any]]:
    if not isinstance(forms, list) or not forms:
        fail("problem-curation.json must contain systemForms")

    result: list[dict[str, Any]] = []
    form_ids: set[str] = set()
    primary_ids: list[int] = []
    for form in forms:
        if not isinstance(form, dict):
            fail("each system form must be an object")
        form_id = form.get("id")
        if not isinstance(form_id, str) or not form_id:
            fail("system form is missing id")
        if form_id in form_ids:
            fail(f"duplicate system form id: {form_id}")
        form_ids.add(form_id)

        for key in ("label", "description"):
            if not isinstance(form.get(key), str) or not form[key].strip():
                fail(f"system form {form_id} is missing {key}")

        primary = normalized_ids(
            form.get("primaryProblemIds"),
            f"system form {form_id} primaryProblemIds",
        )
        related = normalized_ids(
            form.get("relatedProblemIds"),
            f"system form {form_id} relatedProblemIds",
        )
        overlap = sorted(set(primary) & set(related))
        if overlap:
            fail(
                f"system form {form_id} lists ids as both primary and related: "
                f"{overlap}"
            )
        absent = sorted((set(primary) | set(related)) - fact_ids)
        if absent:
            fail(f"system form {form_id} references absent ids: {absent}")
        primary_ids.extend(primary)
        result.append(
            {
                **form,
                "primaryProblemIds": sorted(primary),
                "relatedProblemIds": sorted(related),
                "problemIds": sorted(set(primary) | set(related)),
                "sourceKind": "local-curation",
                "checkedAt": checked_at,
            }
        )

    duplicated = sorted(
        problem_id
        for problem_id in set(primary_ids)
        if primary_ids.count(problem_id) > 1
    )
    if duplicated:
        fail(f"problem ids have multiple primary system forms: {duplicated}")
    if set(primary_ids) != fact_ids:
        fail(
            "primary system forms must cover every curated problem exactly once; "
            f"missing={sorted(fact_ids - set(primary_ids))}, "
            f"extra={sorted(set(primary_ids) - fact_ids)}"
        )
    return result


def build_payload() -> dict[str, Any]:
    curation = load_json(CURATION_PATH)
    facts = load_problem_bank(FACT_BANK_PATH)
    if curation.get("schemaVersion") != 1:
        fail("problem-curation.json schemaVersion must be 1")
    if facts.get("schemaVersion") != SCHEMA_VERSION:
        fail(f"problems.json schemaVersion must be {SCHEMA_VERSION}")

    curated_problems = curation.get("problems")
    if not isinstance(curated_problems, list):
        fail("problem-curation.json problems must be an array")
    fact_problems = [
        official for official, _local in iter_problem_records(facts)
    ]
    if len(curated_problems) != EXPECTED_PROBLEM_COUNT:
        fail(
            f"expected {EXPECTED_PROBLEM_COUNT} curated problems, "
            f"found {len(curated_problems)}"
        )

    curated_by_id: dict[int, dict[str, Any]] = {}
    for problem in curated_problems:
        if not isinstance(problem, dict) or "id" not in problem:
            fail("curated problem is missing id")
        problem_id = int(problem["id"])
        if problem_id in curated_by_id:
            fail(f"duplicate curated problem id: {problem_id}")
        curated_by_id[problem_id] = problem

    fact_ids: set[int] = set()
    for problem in fact_problems:
        if not isinstance(problem, dict) or "id" not in problem:
            fail("fact problem is missing id")
        problem_id = int(problem["id"])
        if problem_id in fact_ids:
            fail(f"duplicate fact problem id: {problem_id}")
        fact_ids.add(problem_id)

    if set(curated_by_id) != fact_ids:
        fail(
            "curation and fact bank ids differ; "
            f"missing facts={sorted(set(curated_by_id) - fact_ids)}, "
            f"extra facts={sorted(fact_ids - set(curated_by_id))}"
        )

    checked_at = str(curation.get("checkedAt") or "")
    if not checked_at:
        fail("problem-curation.json is missing checkedAt")

    hot100 = curation.get("hot100")
    if not isinstance(hot100, dict):
        fail("problem-curation.json is missing hot100")
    hot_items = hot100.get("items")
    chapters = hot100.get("chapters")
    if not isinstance(hot_items, list):
        fail("hot100.items must be an array")
    if not isinstance(chapters, list) or not chapters:
        fail("hot100.chapters must be a non-empty array")
    if len(hot_items) != EXPECTED_HOT100_COUNT:
        fail(
            f"expected {EXPECTED_HOT100_COUNT} Hot 100 items, "
            f"found {len(hot_items)}"
        )

    normalized_hot_items: list[dict[str, Any]] = []
    hot_ids: list[int] = []
    for item in hot_items:
        if not isinstance(item, dict):
            fail("Hot 100 item must be an object")
        problem_id = int(item["id"])
        if problem_id not in fact_ids:
            fail(f"Hot 100 item {problem_id} has no official fact record")
        hot100_meta = item.get("hot100")
        if not isinstance(hot100_meta, dict):
            fail(f"Hot 100 item {problem_id} is missing hot100 metadata")
        for key in ("chapterId", "chapterLabel", "priority", "sourcePath"):
            if not isinstance(hot100_meta.get(key), str) or not hot100_meta[key]:
                fail(f"Hot 100 item {problem_id} is missing hot100.{key}")
        hot_ids.append(problem_id)
        normalized_hot_items.append(
            {
                **item,
                **hot100_meta,
                "sourceKind": "local-curation",
                "checkedAt": checked_at,
                "factBankCovered": True,
            }
        )
    if len(set(hot_ids)) != len(hot_ids):
        fail("Hot 100 items contain duplicate ids")

    hot_id_set = set(hot_ids)
    preserved_non_hot_ids = sorted(fact_ids - hot_id_set)
    if len(preserved_non_hot_ids) != EXPECTED_PRESERVED_COUNT:
        fail(
            f"expected {EXPECTED_PRESERVED_COUNT} preserved non-Hot problems, "
            f"found {len(preserved_non_hot_ids)}: {preserved_non_hot_ids}"
        )

    system_forms = validate_system_forms(
        curation.get("systemForms"),
        fact_ids,
        checked_at,
    )
    form_by_id = {str(form["id"]): form for form in system_forms}

    for problem_id, problem in curated_by_id.items():
        expected_primary = sorted(
            form_id
            for form_id, form in form_by_id.items()
            if problem_id in form["primaryProblemIds"]
        )
        expected_related = sorted(
            form_id
            for form_id, form in form_by_id.items()
            if problem_id in form["relatedProblemIds"]
        )
        declared = problem.get("systemForms") or {}
        if sorted(declared.get("primary") or []) != expected_primary:
            fail(f"problem {problem_id} primary system forms are stale")
        if sorted(declared.get("related") or []) != expected_related:
            fail(f"problem {problem_id} related system forms are stale")

    chapter_ids: set[str] = set()
    normalized_chapters: list[dict[str, Any]] = []
    for chapter in chapters:
        if not isinstance(chapter, dict):
            fail("Hot 100 chapter must be an object")
        chapter_id = chapter.get("id")
        if not isinstance(chapter_id, str) or not chapter_id:
            fail("Hot 100 chapter is missing id")
        if chapter_id in chapter_ids:
            fail(f"duplicate Hot 100 chapter id: {chapter_id}")
        chapter_ids.add(chapter_id)
        chapter_items = [
            item for item in normalized_hot_items if item["chapterId"] == chapter_id
        ]
        if not chapter_items:
            fail(f"Hot 100 chapter {chapter_id} contains no items")
        normalized_chapters.append(
            {
                **chapter,
                "problemCount": len(chapter_items),
                "coveredCount": len(chapter_items),
                "missingCount": 0,
            }
        )
    if {item["chapterId"] for item in normalized_hot_items} != chapter_ids:
        fail("Hot 100 chapter and item ids differ")

    priority_counts = {
        priority: sum(item["priority"] == priority for item in normalized_hot_items)
        for priority in ("P0", "P1", "P2")
    }

    return {
        "schemaVersion": 2,
        "checkedAt": checked_at,
        "sources": {
            "curation": {
                "kind": "local-curation",
                "path": CURATION_PATH.relative_to(REPO_ROOT).as_posix(),
                "schemaVersion": curation.get("schemaVersion"),
                "problemCount": len(curated_problems),
                "note": (
                    "Hot 100 章节、P0/P1/P2、保留题和九种体系形态"
                    "均以该文件为唯一策展入口。"
                ),
            },
            "factBank": {
                "kind": "official-projection",
                "path": FACT_BANK_PATH.relative_to(REPO_ROOT).as_posix(),
                "schemaVersion": facts.get("schemaVersion"),
                "problemCount": len(fact_ids),
                "generatedAt": facts.get("generatedAt"),
            },
            "hot100": {
                "kind": "local-curation",
                "path": CURATION_PATH.relative_to(REPO_ROOT).as_posix(),
                "checkedAt": checked_at,
                "note": (
                    "章节、优先级与说明来自仓库本地题单；"
                    "不是 LeetCode 官方评级或面试频率证明。"
                ),
            },
            "systemForms": {
                "kind": "local-curation",
                "path": CURATION_PATH.relative_to(REPO_ROOT).as_posix(),
                "checkedAt": checked_at,
                "note": (
                    "主形态互斥并覆盖全部题；关联形态允许一题多归属。"
                    "分组是本地人工归类，不是唯一正确分类。"
                ),
            },
        },
        "coverage": {
            "curatedIds": sorted(curated_by_id),
            "factIds": sorted(fact_ids),
            "hot100Ids": sorted(hot_id_set),
            "preservedNonHotIds": preserved_non_hot_ids,
        },
        "hot100": {
            "totalIds": len(hot_id_set),
            "coveredIds": sorted(hot_id_set),
            "missingIds": [],
            "priorityCounts": priority_counts,
            "chapters": normalized_chapters,
            "items": normalized_hot_items,
        },
        "systemForms": system_forms,
    }


def main() -> None:
    payload = build_payload()
    OUTPUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        "Built problem bank views: "
        f"{payload['hot100']['totalIds']} Hot 100 ids, "
        f"{len(payload['coverage']['preservedNonHotIds'])} preserved non-Hot ids, "
        f"{len(payload['systemForms'])} multi-form groups."
    )


if __name__ == "__main__":
    main()
