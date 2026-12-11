#!/usr/bin/env python3
"""Build the stable problem curation source from the local Hot 100 lists."""

from __future__ import annotations

import json
import re
from pathlib import Path

from problem_schema import iter_problem_records, load_problem_bank


REPO_ROOT = Path(__file__).resolve().parents[3]
LIBRARY_ROOT = REPO_ROOT / "学习文库" / "算法学习"
HOT100_ROOT = REPO_ROOT / "LeetCode-系统复习" / "04-Hot100题单"
FACT_BANK_PATH = LIBRARY_ROOT / "problems.json"
OUTPUT_PATH = LIBRARY_ROOT / "problem-curation.json"
CHECKED_AT = "2026-11-03"

CHAPTERS = [
    ("01-排序.md", "sorting", "排序"),
    ("02-数据结构.md", "data-structures", "数据结构"),
    ("03-常规题型.md", "general", "常规题型"),
    ("04-回溯.md", "backtracking", "回溯"),
    ("05-贪心.md", "greedy", "贪心"),
    ("06-动态规划.md", "dynamic-programming", "动态规划"),
    ("07-图与拓扑.md", "graph-topology", "图与拓扑"),
]

PRIORITY_HEADING = re.compile(r"^##\s+(P[012])\s*$")
PROBLEM_LINK = re.compile(
    r"^- \[[ xX]\] \[(\d+)\s+([^\]]+)\]"
    r"\((https://leetcode\.cn/problems/[^/]+/)\)[：:]\s*(.+)$"
)

SYSTEM_FORMS = [
    {
        "id": "query-index",
        "label": "查询、历史与索引",
        "description": "反复回答“以前是否出现、前缀是什么、目标落在哪里”。",
        "primaryProblemIds": [
            1, 49, 128, 169, 208, 238, 240, 287, 338, 448, 461, 560,
        ],
        "relatedProblemIds": [15, 121, 141, 142, 560, 739],
    },
    {
        "id": "sequence-window",
        "label": "顺序、窗口与区间",
        "description": "连续区间只从两端增删，或只需维护一段正在观察的范围。",
        "primaryProblemIds": [
            3, 5, 14, 15, 19, 31, 48, 54, 56, 76, 121, 122, 141, 142,
            148, 152, 160, 209, 234, 283, 438, 581, 647,
        ],
        "relatedProblemIds": [1, 11, 42, 84, 239, 560],
    },
    {
        "id": "execution-order",
        "label": "表达式、括号与执行顺序",
        "description": "后来的符号必须先于前面的对象结算，或需要显式保存执行现场。",
        "primaryProblemIds": [20, 22, 150, 224, 232, 394, 1249],
        "relatedProblemIds": [32, 301],
    },
    {
        "id": "frontier",
        "label": "前沿、极值与候选淘汰",
        "description": "只关心当前最值得处理的一端，或一次比较就能排除一批候选。",
        "primaryProblemIds": [11, 42, 45, 55, 84, 239, 406, 621, 739],
        "relatedProblemIds": [23, 121, 122, 169, 215, 347, 739],
    },
    {
        "id": "selection",
        "label": "选择、排序与第 K 个",
        "description": "答案由顺序、分界位置或候选集合中的前若干名决定。",
        "primaryProblemIds": [4, 23, 33, 34, 75, 215, 347],
        "relatedProblemIds": [15, 31, 56, 148, 215, 240, 347, 406, 581],
    },
    {
        "id": "state-reuse",
        "label": "状态、转移与子问题复用",
        "description": "同一更小问题从多条路径重复到达，保存结果后按依赖顺序复用。",
        "primaryProblemIds": [
            10, 32, 53, 62, 64, 70, 72, 85, 96, 139, 198, 221, 279,
            300, 309, 312, 322, 337, 416, 494,
        ],
        "relatedProblemIds": [5, 53, 124, 139, 300, 322, 337, 494],
    },
    {
        "id": "search-reachability",
        "label": "图、搜索与可达性",
        "description": "对象之间存在转移关系，需要寻找路径、连通块、排列或合法构造。",
        "primaryProblemIds": [17, 39, 46, 78, 79, 127, 200, 207, 301, 399],
        "relatedProblemIds": [17, 22, 39, 46, 78, 79, 127, 200, 207, 301, 399, 494],
    },
    {
        "id": "recursive-hierarchy",
        "label": "递归、层次与树结构",
        "description": "问题由相同形状的更小部分组成，当前层依赖子结果或父子关系。",
        "primaryProblemIds": [
            2, 21, 94, 98, 101, 102, 104, 105, 114, 124, 206, 226,
            236, 437, 538, 543, 617,
        ],
        "relatedProblemIds": [2, 21, 94, 98, 101, 102, 104, 105, 114, 124, 206, 226, 236, 297, 437, 538, 543, 617],
    },
    {
        "id": "design-transform",
        "label": "设计、变换与操作约束",
        "description": "重点不是单一答案，而是一组操作、状态边界或输入输出的重新表达。",
        "primaryProblemIds": [7, 9, 136, 146, 155, 297],
        "relatedProblemIds": [146, 155, 208, 232, 297],
    },
]


def fail(message: str) -> None:
    raise ValueError(message)


def parse_hot100() -> tuple[list[dict], list[dict]]:
    items: list[dict] = []
    chapters: list[dict] = []
    seen_ids: set[int] = set()

    for filename, chapter_id, chapter_label in CHAPTERS:
        path = HOT100_ROOT / filename
        if not path.is_file():
            fail(f"missing Hot 100 chapter: {path.relative_to(REPO_ROOT)}")

        current_priority: str | None = None
        chapter_items: list[dict] = []
        for line_number, raw_line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            line = raw_line.strip()
            priority_match = PRIORITY_HEADING.match(line)
            if priority_match:
                current_priority = priority_match.group(1)
                continue
            if line.startswith("## "):
                current_priority = None
                continue
            if not line.startswith("- ["):
                continue

            match = PROBLEM_LINK.match(line)
            if not match:
                fail(
                    f"{path.relative_to(REPO_ROOT)}:{line_number}: "
                    "problem row does not match the expected link format"
                )
            if current_priority is None:
                fail(
                    f"{path.relative_to(REPO_ROOT)}:{line_number}: "
                    "problem row is outside a P0/P1/P2 section"
                )

            problem_id = int(match.group(1))
            if problem_id in seen_ids:
                fail(f"duplicate Hot 100 problem id: {problem_id}")
            seen_ids.add(problem_id)
            source_url = match.group(3)
            slug_match = re.search(r"/problems/([^/]+)/", source_url)
            if not slug_match:
                fail(f"cannot parse slug from {source_url}")
            item = {
                "id": problem_id,
                "titleCn": match.group(2).strip(),
                "slug": slug_match.group(1),
                "sourceUrl": source_url,
                "hot100": {
                    "chapterId": chapter_id,
                    "chapterLabel": chapter_label,
                    "priority": current_priority,
                    "note": match.group(4).strip(),
                    "sourcePath": path.relative_to(REPO_ROOT).as_posix(),
                },
            }
            items.append(item)
            chapter_items.append(item)

        if not chapter_items:
            fail(f"Hot 100 chapter has no problem rows: {path.relative_to(REPO_ROOT)}")
        chapters.append(
            {
                "id": chapter_id,
                "label": chapter_label,
                "sourcePath": path.relative_to(REPO_ROOT).as_posix(),
                "problemCount": len(chapter_items),
            }
        )

    if len(items) != 100:
        fail(f"Hot 100 source must contain 100 unique ids, got {len(items)}")
    return items, chapters


def local_solution_records() -> dict[int, dict]:
    if not FACT_BANK_PATH.is_file():
        return {}
    payload = load_problem_bank(FACT_BANK_PATH)
    records: dict[int, dict] = {}
    for official, local in iter_problem_records(payload):
        problem_id = int(official["id"])
        relative_path = local.get("relativePath")
        if not isinstance(relative_path, str) or not relative_path:
            continue
        records[problem_id] = {
            "relativePath": relative_path,
            "primaryPattern": local.get("primaryPattern"),
        }
    return records


def validate_system_forms(items: list[dict]) -> list[dict]:
    all_ids = {int(item["id"]) for item in items}
    primary_ids: list[int] = []
    result: list[dict] = []
    seen_group_ids: set[str] = set()

    for group in SYSTEM_FORMS:
        group_id = group["id"]
        if group_id in seen_group_ids:
            fail(f"duplicate system form id: {group_id}")
        seen_group_ids.add(group_id)

        primary = list(group["primaryProblemIds"])
        related = list(group["relatedProblemIds"])
        if len(primary) != len(set(primary)):
            fail(f"duplicate primary problem id inside system form {group_id}")
        if len(related) != len(set(related)):
            fail(f"duplicate related problem id inside system form {group_id}")
        absent = sorted((set(primary) | set(related)) - all_ids)
        if absent:
            fail(f"system form {group_id} references absent ids: {absent}")
        primary_ids.extend(primary)

        normalized = {
            **group,
            "primaryProblemIds": sorted(primary),
            "relatedProblemIds": sorted(set(related) - set(primary)),
            "problemIds": sorted(set(primary) | set(related)),
        }
        result.append(normalized)

    duplicated = sorted(
        problem_id
        for problem_id in set(primary_ids)
        if primary_ids.count(problem_id) > 1
    )
    if duplicated:
        fail(f"problem ids mapped to multiple primary system forms: {duplicated}")
    if set(primary_ids) != all_ids:
        fail(
            "primary system forms must cover every curated problem; "
            f"missing={sorted(all_ids - set(primary_ids))}, "
            f"extra={sorted(set(primary_ids) - all_ids)}"
        )
    return result


def build_payload() -> dict:
    hot100_items, chapters = parse_hot100()
    solutions = local_solution_records()
    fact_payload = load_problem_bank(FACT_BANK_PATH)
    fact_by_id = {
        int(official["id"]): official
        for official, _local in iter_problem_records(fact_payload)
    }
    by_id = {int(item["id"]): item for item in hot100_items}

    for problem_id, solution in solutions.items():
        if problem_id in by_id:
            by_id[problem_id]["localSolution"] = solution
            continue
        source = fact_by_id.get(problem_id)
        if source is None:
            fail(f"cannot find local solution source for problem {problem_id}")
        by_id[problem_id] = {
            "id": problem_id,
            "titleCn": source["titleCn"],
            "slug": source["slug"],
            "sourceUrl": source["sourceUrl"],
            "hot100": None,
            "localSolution": solution,
        }

    items = [by_id[problem_id] for problem_id in sorted(by_id)]
    system_forms = validate_system_forms(items)
    for item in items:
        primary_forms = [
            group["id"]
            for group in system_forms
            if int(item["id"]) in group["primaryProblemIds"]
        ]
        related_forms = [
            group["id"]
            for group in system_forms
            if int(item["id"]) in group["relatedProblemIds"]
        ]
        item["systemForms"] = {
            "primary": primary_forms,
            "related": related_forms,
        }

    return {
        "schemaVersion": 1,
        "checkedAt": CHECKED_AT,
        "sources": {
            "hot100": {
                "kind": "local-curation",
                "root": HOT100_ROOT.relative_to(REPO_ROOT).as_posix(),
                "note": "章节与 P0/P1/P2 来自仓库内七个本地题单文件。",
            },
            "preservedSolutions": {
                "kind": "local-content-index",
                "path": FACT_BANK_PATH.relative_to(REPO_ROOT).as_posix(),
                "note": (
                    "保留现有本地题解；非 Hot 100 题不会因事实库同步而删除。"
                ),
            },
        },
        "hot100": {
            "checkedAt": CHECKED_AT,
            "chapters": chapters,
            "items": hot100_items,
        },
        "systemForms": system_forms,
        "problems": items,
    }


def main() -> None:
    payload = build_payload()
    OUTPUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    hot100_total = len(payload["hot100"]["items"])
    print(
        f"Built problem curation: {len(payload['problems'])} problems "
        f"({hot100_total} Hot 100), {len(payload['systemForms'])} system forms."
    )


if __name__ == "__main__":
    main()
