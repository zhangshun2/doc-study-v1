#!/usr/bin/env python3
"""Build the static algorithm learning site from the Obsidian source tree."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
SITE_DIR = ROOT / "site"
SOURCE_DIR = ROOT / "学习文库" / "算法学习"
REVIEW_DIR = ROOT / "LeetCode-系统复习"
EXPERIMENT_PATH = (
    REVIEW_DIR / "07-分析法实验" / "analysis-experiments.json"
)
PROBLEM_VIEWS_PATH = SOURCE_DIR / "problem-bank-views.json"
OUTPUT_DIR = ROOT / "_site"
SOURCE_ROOTS = [
    (SOURCE_DIR, ""),
    (REVIEW_DIR, "LeetCode-系统复习/"),
]

SKIP_DIRS = {".obsidian", "__pycache__"}
SKIP_FILES = {".DS_Store"}
TEMPLATE_PREFIX = "99-模板/"

TOPIC_ORDER = [
    "数组与哈希",
    "哈希表",
    "双指针",
    "滑动窗口",
    "二分查找",
    "字符串",
    "数学",
    "链表",
    "栈",
    "单调结构",
    "单调栈",
    "二叉树",
    "图与搜索",
    "图与广度优先",
    "回溯",
    "动态规划",
    "贪心",
    "排序",
    "堆与选择",
    "矩阵与模拟",
    "设计",
    "位运算",
]

CATEGORY_LABELS = {
    "guide": "总览",
    "dashboard": "学习看板",
    "map": "知识地图",
    "problems": "题目文档",
    "core": "核心模型",
    "models": "完整建模",
    "concepts": "概念专题",
    "comparisons": "跨题对照",
    "java": "Java 速查",
    "resources": "方法与资料",
    "review": "系统复习",
}

GROUP_ORDER = [
    "guide",
    "dashboard",
    "map",
    "problems",
    "core",
    "models",
    "concepts",
    "comparisons",
    "java",
    "resources",
    "review",
]

REVIEW_TOPIC_ORDER = [
    "总入口",
    "复习计划",
    "单题流程",
    "学习记录",
    "分析法实验",
    "基础公开课",
    "标签公开课",
    "Hot 100 题单",
    "学习基准",
]

REVIEW_TOPIC_LABELS = {
    "01-复习计划": "复习计划",
    "02-基础公开课": "基础公开课",
    "03-标签公开课": "标签公开课",
    "04-Hot100题单": "Hot 100 题单",
    "05-单题流程": "单题流程",
    "06-学习记录": "学习记录",
    "07-分析法实验": "分析法实验",
    "99-Skill": "学习基准",
}

DIFFICULTY_ORDER = ["Easy", "Medium", "Hard"]

HANDOFF_NUMBERS = list(range(1, 10))


def slugify_heading(text: str) -> str:
    value = text.strip().lower()
    value = re.sub(
        r"[`*_~\[\](){}<>#!?,.;:'\"“”‘’、，。！？：；（）【】《》]",
        "",
        value,
    )
    value = re.sub(r"\s+", "-", value)
    value = re.sub(r"-+", "-", value)
    return value.strip("-")


def handoff_analysis(doc: dict[str, Any] | None) -> dict[str, Any]:
    if not doc:
        return {
            "status": "conclusion-first",
            "label": "未记录完整推导链",
            "completedHandoffs": [],
            "missingHandoffs": HANDOFF_NUMBERS,
            "anchors": {},
            "availableStages": [1],
        }

    anchors: dict[str, str] = {}
    for heading in doc.get("headings") or []:
        text = str(heading.get("text") or "")
        anchor = str(heading.get("anchor") or "")
        match = re.search(r"交接\s*([1-9])", text)
        if not match or not anchor:
            continue
        handoff = int(match.group(1))
        anchors.setdefault(str(handoff), anchor)

    completed = sorted(int(key) for key in anchors)
    missing = [number for number in HANDOFF_NUMBERS if number not in completed]
    if not completed:
        status = "conclusion-first"
        label = "未记录完整推导链"
    elif not missing:
        status = "complete"
        label = "推导节点齐全，未做闭卷验证"
    else:
        status = "partial"
        label = "推导节点不完整"

    available_stages = [1]
    if 2 in completed:
        available_stages.append(2)
    if {3, 4, 5}.issubset(completed):
        available_stages.append(3)
    if 6 in completed:
        available_stages.append(4)
    if 7 in completed:
        available_stages.append(5)
    if 8 in completed:
        available_stages.append(6)
    if 9 in completed:
        available_stages.append(7)

    return {
        "status": status,
        "label": label,
        "completedHandoffs": completed,
        "missingHandoffs": missing,
        "anchors": anchors,
        "availableStages": available_stages,
    }


def review_entry_status(doc: dict[str, Any] | None) -> dict[str, Any]:
    if not doc:
        return {"status": "missing", "label": "复习字段结构缺失", "anchor": ""}
    for heading in doc.get("headings") or []:
        text = str(heading.get("text") or "")
        if "复习闭环" not in text:
            continue
        if doc.get("reviewStatus") is None:
            return {
                "status": "partial",
                "label": "复习字段有，调度字段缺失",
                "anchor": str(heading.get("anchor") or ""),
            }
        return {
            "status": "complete",
            "label": "复习字段结构完整",
            "anchor": str(heading.get("anchor") or ""),
        }
    return {"status": "missing", "label": "复习字段结构缺失", "anchor": ""}


class FragmentTextExtractor(HTMLParser):
    """Extract readable text and list items without adding a parser dependency."""

    BLOCK_TAGS = {"br", "p", "li", "pre", "ul", "ol", "div"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.items: list[str] = []
        self._item_parts: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "sup":
            self.parts.append("^")
            if self._item_parts is not None:
                self._item_parts.append("^")
        if tag == "li":
            self._item_parts = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "li" and self._item_parts is not None:
            item = re.sub(r"\s+", " ", "".join(self._item_parts)).strip()
            if item:
                self.items.append(item)
            self._item_parts = None
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        self.parts.append(data)
        if self._item_parts is not None:
            self._item_parts.append(data)

    @property
    def text(self) -> str:
        value = "".join(self.parts).replace("\xa0", " ")
        lines = [re.sub(r"[ \t]+", " ", line).strip() for line in value.splitlines()]
        return "\n".join(line for line in lines if line)


def html_fragment_text(fragment: str) -> str:
    parser = FragmentTextExtractor()
    parser.feed(fragment)
    parser.close()
    return parser.text


def html_fragment_items(fragment: str) -> list[str]:
    parser = FragmentTextExtractor()
    parser.feed(fragment)
    parser.close()
    return parser.items


def unique_strings(values: list[Any]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        text = str(value).strip() if value is not None else ""
        if not text or text in seen:
            continue
        seen.add(text)
        result.append(text)
    return result


def load_problem_bank_views(
    problems_payload: dict[str, Any],
) -> dict[str, Any]:
    if not PROBLEM_VIEWS_PATH.is_file():
        raise FileNotFoundError(
            f"缺少显式题库视图：{PROBLEM_VIEWS_PATH}. "
            "先运行 学习文库/算法学习/tools/build_problem_bank_views.py"
        )
    payload = json.loads(PROBLEM_VIEWS_PATH.read_text(encoding="utf-8"))
    if payload.get("schemaVersion") != 2:
        raise ValueError("problem-bank-views.json 的 schemaVersion 必须是 2")
    if not isinstance(payload.get("checkedAt"), str) or not payload["checkedAt"]:
        raise ValueError("problem-bank-views.json 缺少 checkedAt")

    fact_ids = {
        int(record["officialProblem"]["id"])
        for record in problems_payload.get("problems") or []
        if isinstance(record, dict)
        and isinstance(record.get("officialProblem"), dict)
        and "id" in record["officialProblem"]
    }
    hot100 = payload.get("hot100")
    if not isinstance(hot100, dict):
        raise ValueError("problem-bank-views.json 缺少 hot100 对象")
    items = hot100.get("items")
    if not isinstance(items, list) or len(items) != 100:
        raise ValueError("Hot 100 视图必须显式列出 100 道题")

    hot_ids: list[int] = []
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Hot 100 第 {index} 条必须是对象")
        try:
            problem_id = int(item["id"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Hot 100 第 {index} 条缺少合法题号") from exc
        for key in (
            "titleCn",
            "sourceUrl",
            "chapterId",
            "chapterLabel",
            "sourcePath",
            "sourceKind",
            "checkedAt",
        ):
            if not isinstance(item.get(key), str) or not item[key]:
                raise ValueError(f"Hot 100 题 {problem_id} 缺少 {key}")
        if item.get("priority") not in {"P0", "P1", "P2"}:
            raise ValueError(f"Hot 100 题 {problem_id} 的 priority 非法")
        if not isinstance(item.get("factBankCovered"), bool):
            raise ValueError(f"Hot 100 题 {problem_id} 缺少 factBankCovered")
        hot_ids.append(problem_id)

    if len(set(hot_ids)) != len(hot_ids):
        raise ValueError("Hot 100 视图包含重复题号")
    if hot100.get("totalIds") != len(hot_ids):
        raise ValueError("Hot 100 totalIds 与 items 数量不一致")

    expected_covered = sorted(set(hot_ids) & fact_ids)
    expected_missing = sorted(set(hot_ids) - fact_ids)
    if sorted(hot100.get("coveredIds") or []) != expected_covered:
        raise ValueError("Hot 100 coveredIds 与事实库交集不一致")
    if sorted(hot100.get("missingIds") or []) != expected_missing:
        raise ValueError("Hot 100 missingIds 与事实库差集不一致")
    for item in items:
        if bool(item["factBankCovered"]) != (int(item["id"]) in fact_ids):
            raise ValueError(f"Hot 100 题 {item['id']} 的 factBankCovered 不一致")

    chapters = hot100.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        raise ValueError("Hot 100 视图缺少 chapters")
    chapter_ids: set[str] = set()
    for chapter in chapters:
        if not isinstance(chapter, dict):
            raise ValueError("Hot 100 chapter 必须是对象")
        chapter_id = chapter.get("id")
        if not isinstance(chapter_id, str) or not chapter_id:
            raise ValueError("Hot 100 chapter 缺少 id")
        if chapter_id in chapter_ids:
            raise ValueError(f"Hot 100 chapter id 重复：{chapter_id}")
        chapter_ids.add(chapter_id)
        chapter_items = [
            item for item in items if item["chapterId"] == chapter_id
        ]
        if not chapter_items:
            raise ValueError(f"Hot 100 chapter {chapter_id} 没有题目")
        covered_count = sum(item["factBankCovered"] for item in chapter_items)
        if chapter.get("problemCount") != len(chapter_items):
            raise ValueError(f"Hot 100 chapter {chapter_id} 的 problemCount 不一致")
        if chapter.get("coveredCount") != covered_count:
            raise ValueError(f"Hot 100 chapter {chapter_id} 的 coveredCount 不一致")
        if chapter.get("missingCount") != len(chapter_items) - covered_count:
            raise ValueError(f"Hot 100 chapter {chapter_id} 的 missingCount 不一致")
    if {item["chapterId"] for item in items} != chapter_ids:
        raise ValueError("Hot 100 chapter 与题目列表不一致")
    if len(fact_ids) != 111:
        raise ValueError(f"当前事实库必须包含 111 道策展题，实际为 {len(fact_ids)}")
    if len(hot_ids) != 100:
        raise ValueError(f"当前 Hot 100 题单必须包含 100 道题，实际为 {len(hot_ids)}")
    coverage = payload.get("coverage")
    if not isinstance(coverage, dict):
        raise ValueError("problem-bank-views.json 缺少 coverage")
    if sorted(coverage.get("curatedIds") or []) != sorted(fact_ids):
        raise ValueError("coverage.curatedIds 与事实库不一致")
    if sorted(coverage.get("hot100Ids") or []) != sorted(hot_ids):
        raise ValueError("coverage.hot100Ids 与 Hot 100 items 不一致")
    if sorted(coverage.get("factIds") or []) != sorted(fact_ids):
        raise ValueError("coverage.factIds 与事实库不一致")
    if sorted(coverage.get("preservedNonHotIds") or []) != sorted(
        fact_ids - set(hot_ids)
    ):
        raise ValueError("coverage.preservedNonHotIds 与事实库差集不一致")
    if len(coverage.get("preservedNonHotIds") or []) != 11:
        raise ValueError("当前应保留 11 道非 Hot 100 题目")

    system_forms = payload.get("systemForms")
    if not isinstance(system_forms, list) or not system_forms:
        raise ValueError("problem-bank-views.json 缺少 systemForms")
    group_ids: set[str] = set()
    primary_ids: list[int] = []
    for group in system_forms:
        if not isinstance(group, dict):
            raise ValueError("systemForms 每一项必须是对象")
        group_id = group.get("id")
        if not isinstance(group_id, str) or not group_id:
            raise ValueError("systemForms 缺少 id")
        if group_id in group_ids:
            raise ValueError(f"systemForms id 重复：{group_id}")
        group_ids.add(group_id)
        for key in ("label", "description", "sourceKind", "checkedAt"):
            if not isinstance(group.get(key), str) or not group[key]:
                raise ValueError(f"systemForms {group_id} 缺少 {key}")
        primary = [int(problem_id) for problem_id in group.get("primaryProblemIds") or []]
        related = [int(problem_id) for problem_id in group.get("relatedProblemIds") or []]
        combined = [int(problem_id) for problem_id in group.get("problemIds") or []]
        if len(primary) != len(set(primary)):
            raise ValueError(f"systemForms {group_id} 的 primaryProblemIds 包含重复题号")
        if len(related) != len(set(related)):
            raise ValueError(f"systemForms {group_id} 的 relatedProblemIds 包含重复题号")
        if set(primary) & set(related):
            raise ValueError(f"systemForms {group_id} 的同一题不能既是主形态又是关联形态")
        if sorted(combined) != sorted(set(primary) | set(related)):
            raise ValueError(f"systemForms {group_id} 的 problemIds 必须等于主形态与关联形态并集")
        absent = sorted((set(primary) | set(related)) - fact_ids)
        if absent:
            raise ValueError(f"systemForms {group_id} 引用不存在题号：{absent}")
        primary_ids.extend(primary)
    duplicated = sorted(
        problem_id for problem_id in set(primary_ids) if primary_ids.count(problem_id) > 1
    )
    if duplicated:
        raise ValueError(f"同一题有多个主体系形态：{duplicated}")
    if set(primary_ids) != fact_ids:
        raise ValueError(
            "每道题必须恰好有一个主 systemForm；"
            f"缺少 {sorted(fact_ids - set(primary_ids))}，"
            f"多余 {sorted(set(primary_ids) - fact_ids)}"
        )
    return payload


def split_official_html(content: str) -> dict[str, str]:
    example = re.search(
        r"<p[^>]*>\s*<strong[^>]*>\s*示例",
        content,
        flags=re.IGNORECASE,
    )
    constraints = re.search(
        r"(?:<p[^>]*>\s*)?<strong[^>]*>\s*提示\s*[：:]\s*</strong>",
        content,
        flags=re.IGNORECASE,
    )
    advanced = re.search(
        r"(?:<p[^>]*>\s*)?<strong[^>]*>\s*进阶\s*[：:]\s*</strong>",
        content,
        flags=re.IGNORECASE,
    )

    description_end = min(
        [
            match.start()
            for match in (example, constraints)
            if match is not None
        ]
        or [len(content)]
    )
    constraints_start = constraints.end() if constraints else description_end
    constraints_end = advanced.start() if advanced else len(content)
    advanced_start = advanced.end() if advanced else len(content)

    return {
        "descriptionHtml": content[:description_end].strip(),
        "constraintsHtml": content[constraints_start:constraints_end].strip(),
        "advancedHtml": content[advanced_start:].strip() if advanced else "",
    }


def complexity_sentences(text: str) -> list[str]:
    result: list[str] = []
    for sentence in re.split(r"[。；\n]+", text):
        normalized = re.sub(r"\s+", " ", sentence).strip()
        if not normalized:
            continue
        if "复杂度" not in normalized and not re.search(r"\bO\s*\(", normalized):
            continue
        if normalized not in result:
            result.append(normalized)
    return result


def first_matching_anchor(doc: dict[str, Any], candidates: list[str]) -> str:
    for candidate in candidates:
        for heading in doc.get("headings") or []:
            text = str(heading.get("text") or "")
            if candidate in text:
                return str(heading.get("anchor") or "")
    return ""


def build_fact_bank(
    problems_payload: dict[str, Any],
    docs: dict[str, dict[str, Any]],
    problem_bank_views: dict[str, Any],
    analysis_experiments: dict[str, Any],
) -> dict[str, Any]:
    if problems_payload.get("schemaVersion") != 5:
        raise ValueError(
            "problems.json 的 schemaVersion 必须是 5，"
            f"实际为 {problems_payload.get('schemaVersion')!r}"
        )
    experiment_by_id = {
        int(problem["id"]): problem
        for problem in analysis_experiments.get("problems") or []
        if isinstance(problem, dict) and "id" in problem
    }

    def selected_evidence(problem_id: int, key: str) -> str:
        experiment = experiment_by_id.get(problem_id)
        if not experiment:
            return "not-tested"
        selected_path = experiment.get("selectedPath")
        for path in experiment.get("paths") or []:
            if path.get("id") == selected_path:
                return str((path.get("evidence") or {}).get(key) or "not-tested")
        return "not-tested"

    hot100_items = {
        int(item["id"]): item for item in problem_bank_views["hot100"]["items"]
    }
    system_forms_by_problem: dict[int, list[dict[str, Any]]] = {}
    for group in problem_bank_views["systemForms"]:
        for role, key in (
            ("primary", "primaryProblemIds"),
            ("related", "relatedProblemIds"),
        ):
            for problem_id in group.get(key) or []:
                system_forms_by_problem.setdefault(int(problem_id), []).append(
                    {
                        "id": group["id"],
                        "label": group["label"],
                        "role": role,
                        "sourceKind": group["sourceKind"],
                        "checkedAt": group["checkedAt"],
                    }
                )
    records: list[dict[str, Any]] = []
    for item in problems_payload.get("problems") or []:
        if not isinstance(item, dict):
            raise ValueError("problems.json 的 problems 每一项必须是对象")
        official = item.get("officialProblem")
        local = item.get("localCuration")
        if not isinstance(official, dict):
            raise ValueError("problems.json 缺少 officialProblem")
        if not isinstance(local, dict):
            raise ValueError("problems.json 缺少 localCuration")

        problem_id = int(official.get("id"))
        sections = split_official_html(
            official.get("translatedContentHtml") or ""
        )
        structured_complexity = official.get("complexity")
        if not isinstance(structured_complexity, dict):
            raise ValueError(f"题 {problem_id} 缺少结构化 complexity")
        complexity_status = structured_complexity.get("status")
        if complexity_status not in {"required", "advanced-only", "not-specified"}:
            raise ValueError(
                f"题 {problem_id} 的 complexity.status 非法：{complexity_status!r}"
            )
        complexity = {
            "status": complexity_status,
            "required": [
                str(item)
                for item in structured_complexity.get("required") or []
                if str(item).strip()
            ],
            "advanced": [
                str(item)
                for item in structured_complexity.get("advanced") or []
                if str(item).strip()
            ],
            "note": str(structured_complexity.get("note") or ""),
        }
        local_solution = local.get("localSolution")
        if not isinstance(local_solution, dict):
            local_solution = {}
        solution_path = str(
            local_solution.get("relativePath")
            or local.get("relativePath")
            or ""
        )
        solution_doc = docs.get(solution_path)
        official_tags = []
        seen_tags: set[str] = set()
        for tag in official.get("officialTags") or []:
            translated = str(tag.get("translatedName") or tag.get("name") or "").strip()
            if not translated or translated in seen_tags:
                continue
            seen_tags.add(translated)
            official_tags.append(
                {
                    "name": str(tag.get("name") or translated),
                    "translatedName": translated,
                    "slug": str(tag.get("slug") or ""),
                }
            )

        human_chain = handoff_analysis(solution_doc)
        review_entry = review_entry_status(solution_doc)
        system_forms = system_forms_by_problem.get(problem_id) or []
        primary_forms = [
            form for form in system_forms if form["role"] == "primary"
        ]
        related_forms = [
            form for form in system_forms if form["role"] == "related"
        ]
        if len(primary_forms) != 1:
            raise ValueError(
                f"题 {problem_id} 应恰好有一个主体系形态，实际为 {len(primary_forms)}"
            )
        hot100_item = hot100_items.get(problem_id)
        solution_links = None
        if solution_doc:
            solution_links = {
                "path": solution_path,
                "title": solution_doc["title"],
                "reasoningAnchor": first_matching_anchor(
                    solution_doc,
                    ["核心观察", "最优方案推导", "最优方案"],
                ),
                "answerAnchor": first_matching_anchor(
                    solution_doc,
                    ["正确性与不变量", "复杂度", "最优方案推导"],
                ),
                "codeAnchor": first_matching_anchor(
                    solution_doc,
                    ["Java 实现", "LeetCode 可直接提交代码"],
                ),
            }
        records.append(
            {
                "officialProblem": official,
                "localCuration": local,
                "id": problem_id,
                "slug": official.get("slug"),
                "titleCn": official.get("titleCn"),
                "titleEn": official.get("titleEn"),
                "difficulty": official.get("difficulty"),
                "sourceUrl": official.get("sourceUrl"),
                "sourceCheckedAt": official.get("sourceCheckedAt"),
                "hot100": (
                    {
                        "chapterId": hot100_item["chapterId"],
                        "chapterLabel": hot100_item["chapterLabel"],
                        "priority": hot100_item["priority"],
                        "sourcePath": hot100_item["sourcePath"],
                        "sourceKind": hot100_item["sourceKind"],
                        "checkedAt": hot100_item["checkedAt"],
                    }
                    if hot100_item
                    else None
                ),
                "officialTags": official_tags,
                "descriptionHtml": (
                    official.get("descriptionHtml")
                    or sections["descriptionHtml"]
                ),
                "constraints": (
                    official.get("constraints")
                    if isinstance(official.get("constraints"), list)
                    else html_fragment_items(sections["constraintsHtml"])
                ),
                "advancedHtml": (
                    official.get("advancedHtml")
                    or sections["advancedHtml"]
                ),
                "complexity": complexity,
                "officialExamples": official.get("officialExamples") or [],
                "officialHints": [
                    hint for hint in (official.get("officialHints") or []) if hint
                ],
                "signature": official.get("signature") or {},
                "javaTemplate": official.get("javaTemplate") or "",
                "exampleTestcases": official.get("exampleTestcases") or "",
                "sourceFactsSha256": official.get("sourceFactsSha256"),
                "sourceContentSha256": official.get("sourceContentSha256"),
                "solution": solution_links,
                "humanChain": human_chain,
                "reviewEntry": review_entry,
                "systemForms": system_forms,
                "primarySystemForms": primary_forms,
                "relatedSystemForms": related_forms,
                "evidence": {
                    "authorReview": selected_evidence(problem_id, "authorReview"),
                    "userClosedBook": selected_evidence(
                        problem_id, "userClosedBook"
                    ),
                    "verifiedRuntime": selected_evidence(
                        problem_id, "verifiedRuntime"
                    ),
                },
            }
        )

    by_id = {record["id"]: record for record in records}

    def record_ids(predicate: Any) -> list[int]:
        return [
            record["id"]
            for record in sorted(
                records,
                key=lambda item: (
                    DIFFICULTY_ORDER.index(item["difficulty"])
                    if item["difficulty"] in DIFFICULTY_ORDER
                    else len(DIFFICULTY_ORDER),
                    item["id"],
                ),
            )
            if predicate(record)
        ]

    official_groups = [
        {
            "id": difficulty,
            "label": {
                "Easy": "简单",
                "Medium": "中等",
                "Hard": "困难",
            }[difficulty],
            "description": "",
            "problemIds": record_ids(
                lambda record, level=difficulty: record["difficulty"] == level
            ),
        }
        for difficulty in DIFFICULTY_ORDER
    ]

    hot100_groups = []
    for chapter in problem_bank_views["hot100"]["chapters"]:
        chapter_items = [
            item
            for item in problem_bank_views["hot100"]["items"]
            if item["chapterId"] == chapter["id"]
        ]
        hot100_groups.append(
            {
                "id": chapter["id"],
                "label": chapter["label"],
                "description": (
                    f"本地题单 {chapter['problemCount']} 道；"
                    f"事实库已覆盖 {chapter['coveredCount']} 道，"
                    f"缺 {chapter['missingCount']} 道。"
                ),
                "problemIds": [
                    int(item["id"])
                    for item in chapter_items
                    if item["factBankCovered"]
                ],
                "missingProblemIds": [
                    int(item["id"])
                    for item in chapter_items
                    if not item["factBankCovered"]
                ],
                "sourcePath": chapter["sourcePath"],
                "sourceKind": "local-curation",
                "checkedAt": problem_bank_views["hot100"].get("checkedAt"),
            }
        )

    tag_labels = sorted(
        {
            tag["translatedName"]
            for record in records
            for tag in record["officialTags"]
        }
    )
    tag_groups = [
        {
            "id": f"tag-{index}",
            "label": label,
            "description": "",
            "problemIds": record_ids(
                lambda record, tag_label=label: any(
                    tag["translatedName"] == tag_label
                    for tag in record["officialTags"]
                )
            ),
        }
        for index, label in enumerate(tag_labels, start=1)
    ]

    system_groups = [
        {
            "id": group["id"],
            "label": group["label"],
            "description": group["description"],
            "primaryProblemIds": sorted(
                int(problem_id) for problem_id in group["primaryProblemIds"]
            ),
            "relatedProblemIds": sorted(
                int(problem_id) for problem_id in group["relatedProblemIds"]
            ),
            "problemIds": sorted(
                int(problem_id) for problem_id in group["problemIds"]
            ),
            "sourcePath": "学习文库/算法学习/problem-bank-views.json",
            "sourceKind": group["sourceKind"],
            "checkedAt": group["checkedAt"],
        }
        for group in problem_bank_views["systemForms"]
    ]

    return {
        "schemaVersion": 2,
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source": {
            "path": "学习文库/算法学习/problems.json",
            "schemaVersion": problems_payload.get("schemaVersion"),
            "generatedAt": problems_payload.get("generatedAt"),
            "problemBankViews": {
                "path": "学习文库/算法学习/problem-bank-views.json",
                "schemaVersion": problem_bank_views.get("schemaVersion"),
                "checkedAt": problem_bank_views.get("checkedAt"),
            },
        },
        "stats": {
            "records": len(records),
            "easy": sum(record["difficulty"] == "Easy" for record in records),
            "medium": sum(record["difficulty"] == "Medium" for record in records),
            "hard": sum(record["difficulty"] == "Hard" for record in records),
            "hot100Total": problem_bank_views["hot100"]["totalIds"],
            "hot100Covered": len(problem_bank_views["hot100"]["coveredIds"]),
            "hot100Missing": len(problem_bank_views["hot100"]["missingIds"]),
            "hot100PriorityCounts": problem_bank_views["hot100"][
                "priorityCounts"
            ],
            "systemFormUnmapped": sum(
                not record["systemForms"] for record in records
            ),
            "localSolutions": sum(
                bool(record["solution"]) for record in records
            ),
            "complexityRequired": sum(
                record["complexity"]["status"] == "required"
                for record in records
            ),
            "complexityAdvancedOnly": sum(
                record["complexity"]["status"] == "advanced-only"
                for record in records
            ),
            "complexityNotSpecified": sum(
                record["complexity"]["status"] == "not-specified"
                for record in records
            ),
            "closedBookVerified": sum(
                record["evidence"]["userClosedBook"] == "complete"
                for record in records
            ),
            "runtimeVerified": sum(
                record["evidence"]["verifiedRuntime"] == "complete"
                for record in records
            ),
            "humanChainComplete": sum(
                record["humanChain"]["status"] == "complete"
                for record in records
            ),
            "humanChainPartial": sum(
                record["humanChain"]["status"] == "partial"
                for record in records
            ),
            "conclusionFirst": sum(
                record["humanChain"]["status"] == "conclusion-first"
                for record in records
            ),
            "reviewEntryComplete": sum(
                record["reviewEntry"]["status"] == "complete"
                for record in records
            ),
            "tags": len(tag_labels),
            "systemForms": len(system_groups),
        },
        "views": {
            "official": {
                "label": "官方事实",
                "description": "只展示 LeetCode 题面、示例、约束、复杂度原文状态、标签、签名与来源；不混入本地推导或推荐算法。",
                "groups": official_groups,
            },
            "analysis": {
                "label": "人工推导",
                "description": "按读题、扩写、对象、慢过程、第一次变化、数据范围、第二次变化、候选比较、方向确认和实现链展开。本页是事后重建材料，不是本人闭卷或学习效果证明。",
                "groups": [
                    {
                        "id": "all-analysis",
                        "label": "全部可分析题目",
                        "description": "",
                        "problemIds": [record["id"] for record in records],
                    }
                ],
            },
            "interview": {
                "label": "本地 Hot 100 章节",
                "description": (
                    "章节与 P0/P1/P2 来自本仓库七个题单文件，"
                    f"核验于 {problem_bank_views['checkedAt']}。"
                    f"本地题单共 {problem_bank_views['hot100']['totalIds']} 题，"
                    f"当前事实库覆盖 {len(problem_bank_views['hot100']['coveredIds'])} 题，"
                    f"仍缺 {len(problem_bank_views['hot100']['missingIds'])} 题。"
                    "这些优先级是本地复习编排，不是 LeetCode 官方评级或面试频率证明。"
                ),
                "groups": hot100_groups,
                "sourcePath": problem_bank_views["sources"]["hot100"]["path"],
                "sourceKind": problem_bank_views["sources"]["hot100"]["kind"],
                "checkedAt": problem_bank_views["checkedAt"],
                "totalIds": problem_bank_views["hot100"]["totalIds"],
                "coveredCount": len(problem_bank_views["hot100"]["coveredIds"]),
                "missingCount": len(problem_bank_views["hot100"]["missingIds"]),
            },
            "system": {
                "label": "本地体系形态",
                "description": (
                    "按操作需求做的九组本地人工归类，题号映射显式保存在 "
                    "problem-bank-views.json；不是 LeetCode 官方分类，"
                    "也不声称每道题只有一种正确归属。"
                ),
                "groups": system_groups,
                "sourceKind": problem_bank_views["sources"]["systemForms"][
                    "kind"
                ],
                "checkedAt": problem_bank_views["sources"]["systemForms"][
                    "checkedAt"
                ],
            },
            "tags": {
                "label": "官方标签",
                "description": "保留 LeetCode 官方标签，用于原样检索；标签只描述题目，不自动证明某个算法方向。",
                "groups": tag_groups,
            },
        },
        "records": records,
        "recordById": {str(key): value for key, value in by_id.items()},
    }


def build_experiment_payload() -> dict[str, Any]:
    if not EXPERIMENT_PATH.exists():
        raise FileNotFoundError(
            f"缺少分析实验数据源：{EXPERIMENT_PATH}"
        )
    payload = json.loads(EXPERIMENT_PATH.read_text(encoding="utf-8"))
    problems = payload.get("problems")
    if not isinstance(problems, list):
        raise ValueError("analysis-experiments.json 的 problems 必须是数组")
    payload["problemById"] = {
        str(problem["id"]): problem
        for problem in problems
        if isinstance(problem, dict) and "id" in problem
    }
    return payload


def relative_files(base: Path) -> list[Path]:
    files: list[Path] = []
    for path in base.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(base)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        if path.name in SKIP_FILES:
            continue
        files.append(relative)
    return sorted(files, key=lambda item: item.as_posix())


def parse_scalar(value: str) -> Any:
    value = value.strip()
    if not value:
        return ""
    if value.startswith("[") and value.endswith("]"):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return [part.strip().strip("\"'") for part in value[1:-1].split(",") if part.strip()]
    if value in {"null", "~"}:
        return None
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    return value.strip("\"'")


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for index in range(1, min(len(lines), 80)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text
    frontmatter: dict[str, Any] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = parse_scalar(value)
    return frontmatter, "\n".join(lines[end + 1 :]).lstrip()


def plain_text(markdown: str) -> str:
    text = re.sub(r"```[^\n]*\n?(.*?)```", r"\1", markdown, flags=re.DOTALL)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"^[>#*\-\d.\s|]+", "", text, flags=re.MULTILINE)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def first_heading(markdown: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    if not match:
        return ""
    return re.sub(r"[*_`]", "", match.group(1)).strip()


def headings(markdown: str) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    used: set[str] = set()
    counts: dict[str, int] = {}
    for match in re.finditer(r"^(#{2,4})\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        label = re.sub(r"[*_`]", "", match.group(2)).strip()
        base = slugify_heading(label) or "section"
        count = counts.get(base, 0) + 1
        counts[base] = count
        anchor = base if count == 1 else f"{base}-{count}"
        while anchor in used:
            count += 1
            counts[base] = count
            anchor = f"{base}-{count}"
        used.add(anchor)
        result.append(
            {
                "level": len(match.group(1)),
                "text": label,
                "anchor": anchor,
            }
        )
    return result


def excerpt(markdown: str) -> str:
    without_heading = re.sub(r"^#{1,6}\s+.*$", "", markdown, flags=re.MULTILINE)
    for block in re.split(r"\n\s*\n", without_heading):
        text = plain_text(block).strip()
        if len(text) < 24:
            continue
        if text.startswith(("|", "```")):
            continue
        return re.sub(r"\s+", " ", text)[:180]
    return ""


def problem_number(path: str) -> int:
    match = re.match(r"(\d+)", Path(path).name)
    return int(match.group(1)) if match else 10**9


def classify(relative: str) -> tuple[str, str]:
    parts = Path(relative).parts
    first = parts[0] if parts else ""
    if first == "LeetCode-系统复习":
        if len(parts) <= 2:
            return "review", "总入口"
        return "review", REVIEW_TOPIC_LABELS.get(parts[1], "其他")
    if first == "题目":
        topic = parts[1] if len(parts) > 1 else "未分类"
        return "problems", topic
    if first == "核心模型":
        topic = parts[1] if len(parts) > 1 else "未分类"
        return "core", topic
    if first == "建模专题":
        if len(parts) > 1 and parts[1] == "T0":
            return "models", "T0 完整建模"
        return "resources", "建模维护"
    if first == "02-概念专题":
        return "concepts", "搜索与回溯"
    if first == "04-跨题对照":
        return "comparisons", "跨题对照"
    if first == "Java速查":
        topic = parts[1] if len(parts) > 1 else "总览"
        return "java", topic
    if first == "学习看板":
        return "dashboard", "复习"
    if first == "01-地图":
        return "map", "知识地图"
    if first == "03-资料":
        return "resources", "方法与资料"
    return "guide", "总览"


def nav_item(path: str, docs: dict[str, dict[str, Any]]) -> dict[str, Any]:
    doc = docs[path]
    return {
        "path": path,
        "title": doc["title"],
        "category": doc["category"],
        "categoryLabel": doc["categoryLabel"],
        "topic": doc["topic"],
    }


def build_nav(docs: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    def items(paths: list[str]) -> list[dict[str, Any]]:
        return [nav_item(path, docs) for path in paths if path in docs]

    problem_topics: list[dict[str, Any]] = []
    problem_paths = [path for path, doc in docs.items() if doc["category"] == "problems"]
    for topic in sorted(
        {docs[path]["topic"] for path in problem_paths},
        key=lambda value: (
            TOPIC_ORDER.index(value) if value in TOPIC_ORDER else len(TOPIC_ORDER),
            value,
        ),
    ):
        topic_paths = sorted(
            [path for path in problem_paths if docs[path]["topic"] == topic],
            key=lambda path: (problem_number(path), docs[path]["title"]),
        )
        problem_topics.append({"label": topic, "items": items(topic_paths)})

    core_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "core"],
        key=lambda path: path,
    )
    model_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "models"],
        key=lambda path: (problem_number(path), path),
    )
    concept_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "concepts"],
        key=lambda path: path,
    )
    comparison_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "comparisons"],
        key=lambda path: path,
    )
    java_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "java"],
        key=lambda path: path,
    )
    resource_paths = sorted(
        [path for path, doc in docs.items() if doc["category"] == "resources"],
        key=lambda path: path,
    )
    review_paths = [path for path, doc in docs.items() if doc["category"] == "review"]
    review_topics: list[dict[str, Any]] = []
    for topic in sorted(
        {docs[path]["topic"] for path in review_paths},
        key=lambda value: (
            REVIEW_TOPIC_ORDER.index(value) if value in REVIEW_TOPIC_ORDER else len(REVIEW_TOPIC_ORDER),
            value,
        ),
    ):
        topic_paths = sorted(
            [path for path in review_paths if docs[path]["topic"] == topic],
            key=lambda path: (problem_number(path), path),
        )
        review_topics.append(
            {
                "label": topic,
                "category": "review",
                "items": items(topic_paths),
            }
        )

    return [
        {
            "id": "start",
            "label": "开始",
            "items": items(
                [
                    "README.md",
                    "00-首页.md",
                    "LeetCode-系统复习/00-总入口.md",
                    "学习看板/README.md",
                    "学习看板/单题复习工作台.md",
                    "01-地图/算法知识地图.md",
                    "03-资料/高效理解与回忆方法.md",
                ]
            ),
        },
        {
            "id": "problems",
            "label": "题库",
            "topics": problem_topics,
        },
        {
            "id": "core",
            "label": "核心模型",
            "items": items(core_paths),
        },
        {
            "id": "models",
            "label": "完整建模",
            "items": items(model_paths),
        },
        {
            "id": "concepts",
            "label": "概念专题",
            "items": items(concept_paths),
        },
        {
            "id": "comparisons",
            "label": "跨题对照",
            "items": items(comparison_paths),
        },
        {
            "id": "java",
            "label": "Java 速查",
            "items": items(java_paths),
        },
        {
            "id": "resources",
            "label": "方法与资料",
            "items": items(resource_paths),
        },
        {
            "id": "review",
            "label": "复习系统",
            "topics": review_topics,
        },
    ]


def build_manifest(
    docs: dict[str, dict[str, Any]],
    fact_bank: dict[str, Any] | None = None,
) -> dict[str, Any]:
    problems = [doc for doc in docs.values() if doc["category"] == "problems"]
    public_docs = {
        path: {key: value for key, value in doc.items() if key != "searchText"}
        for path, doc in docs.items()
    }
    problem_count = len(problems)
    core_count = sum(doc["category"] == "core" for doc in docs.values())
    model_count = sum(doc["category"] == "models" for doc in docs.values())
    concept_count = sum(
        doc["category"] == "concepts" and Path(doc["path"]).name != "README.md"
        for doc in docs.values()
    )
    comparison_count = sum(
        doc["category"] == "comparisons" and Path(doc["path"]).name != "README.md"
        for doc in docs.values()
    )
    java_count = sum(
        doc["category"] == "java" and Path(doc["path"]).name != "00-索引.md"
        for doc in docs.values()
    )
    review_count = sum(doc["category"] == "review" for doc in docs.values())
    review_count += int("学习看板/单题复习工作台.md" in docs)
    today = dt.date.today().isoformat()
    priority_order = {"P0": 0, "P1": 1, "P2": 2}

    def review_order(doc: dict[str, Any]) -> tuple[Any, ...]:
        next_review = doc.get("nextReview")
        return (
            priority_order.get(str(doc.get("priority")), 9),
            next_review if isinstance(next_review, str) else "9999-12-31",
            problem_number(doc["path"]),
            doc["title"],
        )

    scheduled = sorted(
        [
            doc["path"]
            for doc in problems
            if doc.get("reviewStatus") == "待复习"
        ],
        key=lambda path: review_order(docs[path]),
    )
    review_due = [
        path
        for path in scheduled
        if isinstance(docs[path].get("nextReview"), str)
        and docs[path]["nextReview"] <= today
    ]
    review_upcoming = [
        path
        for path in scheduled
        if isinstance(docs[path].get("nextReview"), str)
        and docs[path]["nextReview"] > today
    ]
    review_unarranged = sorted(
        [
            doc["path"]
            for doc in problems
            if doc.get("reviewStatus") == "未安排"
        ],
        key=lambda path: review_order(docs[path]),
    )
    review_reviewed = sorted(
        [
            doc["path"]
            for doc in problems
            if doc.get("reviewStatus") == "已复习"
        ],
        key=lambda path: review_order(docs[path]),
    )
    review_all = sorted(
        [doc["path"] for doc in problems],
        key=lambda path: review_order(docs[path]),
    )
    independent = [
        doc["path"]
        for doc in problems
        if doc.get("mastery") == "可独立实现"
    ]
    transferable = [
        doc["path"]
        for doc in problems
        if doc.get("mastery") == "可迁移"
    ]
    error_counts: dict[str, list[str]] = {}
    for doc in problems:
        for tag in doc.get("errorTags") or []:
            label = str(tag).strip()
            if label:
                error_counts.setdefault(label, []).append(doc["path"])
    review_errors = [
        {"tag": tag, "count": len(paths), "paths": sorted(paths)}
        for tag, paths in sorted(
            error_counts.items(),
            key=lambda item: (-len(item[1]), item[0]),
        )
    ]

    try:
        revision = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        revision = "local"

    manifest = {
        "title": "算法学习与复习库",
        "subtitle": "从理解、复述到独立实现、间隔复现与迁移",
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "revision": revision,
        "sourceLabel": "学习文库 · 算法学习与系统复习",
        "homepage": "README.md",
        "stats": {
            "problems": problem_count,
            "core": core_count,
            "models": model_count,
            "concepts": concept_count,
            "comparisons": comparison_count,
            "java": java_count,
            "reviews": review_count,
            "documents": len(public_docs),
            "reviewDue": len(review_due),
            "reviewScheduled": len(scheduled),
            "reviewUnarranged": len(review_unarranged),
            "reviewReviewed": len(review_reviewed),
            "independent": len(independent),
            "transferable": len(transferable),
        },
        "review": {
            "all": review_all,
            "due": review_due,
            "scheduled": scheduled,
            "upcoming": review_upcoming,
            "unarranged": review_unarranged,
            "reviewed": review_reviewed,
            "independent": independent,
            "transferable": transferable,
            "errors": review_errors,
        },
        "nav": build_nav(docs),
        "docs": public_docs,
    }
    if fact_bank:
        manifest["factBank"] = {
            "sourcePath": fact_bank["source"]["path"],
            "sourceGeneratedAt": fact_bank["source"].get("generatedAt"),
            "stats": fact_bank["stats"],
            "views": {
                key: {
                    "label": view["label"],
                    "description": view["description"],
                }
                for key, view in fact_bank["views"].items()
            },
        }
    return manifest


def build_search_index(
    docs: dict[str, dict[str, Any]],
    fact_bank: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    index: list[dict[str, Any]] = []
    for doc in sorted(docs.values(), key=lambda item: item["path"]):
        if doc.get("isTemplate"):
            continue
        index.append(
            {
                "path": doc["path"],
                "title": doc["title"],
                "category": CATEGORY_LABELS.get(doc["category"], doc["category"]),
                "topic": doc["topic"],
                "headings": [heading["text"] for heading in doc["headings"]],
                "text": doc["searchText"],
            }
        )
    if fact_bank:
        for record in fact_bank["records"]:
            official_text = " ".join(
                [
                    html_fragment_text(record.get("descriptionHtml") or ""),
                    " ".join(record.get("constraints") or []),
                    " ".join(record.get("officialHints") or []),
                    " ".join(
                        tag.get("translatedName", "")
                        for tag in record.get("officialTags") or []
                    ),
                ]
            )
            index.append(
                {
                    "path": f"fact-bank/{record['id']}",
                    "href": f"#/bank?id={record['id']}",
                    "title": f"{record['id']}. {record['titleCn']}",
                    "category": "官方题面事实",
                    "topic": (
                        record["officialTags"][0]["translatedName"]
                        if record.get("officialTags")
                        else "无官方标签"
                    ),
                    "headings": [],
                    "text": re.sub(r"\s+", " ", official_text).strip()[:12000],
                }
            )
    return index


def write_json(path: Path, value: Any, pretty: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if pretty:
        payload = json.dumps(value, ensure_ascii=False, indent=2)
    else:
        payload = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    path.write_text(payload + "\n", encoding="utf-8")


def asset_version() -> str:
    digest = hashlib.sha256()
    for path in sorted((SITE_DIR / "assets").rglob("*")):
        if not path.is_file():
            continue
        digest.update(path.relative_to(SITE_DIR).as_posix().encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()[:10]


def copy_site_files() -> None:
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    shutil.copytree(SITE_DIR / "assets", OUTPUT_DIR / "assets")
    (OUTPUT_DIR / ".nojekyll").write_text("", encoding="utf-8")
    index = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    (OUTPUT_DIR / "index.html").write_text(
        index.replace("__ASSET_VERSION__", asset_version()),
        encoding="utf-8",
    )
    for source_root, prefix in SOURCE_ROOTS:
        for relative in relative_files(source_root):
            source = source_root / relative
            target = OUTPUT_DIR / "content" / prefix / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)


def collect_docs() -> dict[str, dict[str, Any]]:
    docs: dict[str, dict[str, Any]] = {}
    for source_root, prefix in SOURCE_ROOTS:
        for relative_path in relative_files(source_root):
            if relative_path.suffix.lower() != ".md":
                continue
            relative = (Path(prefix) / relative_path).as_posix()
            if relative.startswith(TEMPLATE_PREFIX):
                continue
            markdown = (source_root / relative_path).read_text(encoding="utf-8")
            frontmatter, body = parse_frontmatter(markdown)
            category, topic = classify(relative)
            title = first_heading(body) or frontmatter.get("titleCn") or relative_path.stem
            text = plain_text(body)
            docs[relative] = {
                "path": relative,
                "title": str(title),
                "category": category,
                "categoryLabel": CATEGORY_LABELS.get(category, category),
                "topic": topic,
                "headings": headings(body),
                "excerpt": excerpt(body),
                "searchText": text[:12000],
                "type": frontmatter.get("type"),
                "mastery": frontmatter.get("mastery"),
                "reviewStatus": frontmatter.get("reviewStatus"),
                "nextReview": frontmatter.get("nextReview"),
                "lastReviewed": frontmatter.get("lastReviewed"),
                "topics": frontmatter.get("topics") or [],
                "sourceUrl": frontmatter.get("sourceUrl"),
                "leetcodeId": frontmatter.get("leetcodeId"),
                "difficulty": frontmatter.get("difficulty"),
                "primaryPattern": frontmatter.get("primaryPattern"),
                "priority": frontmatter.get("priority"),
                "errorTags": frontmatter.get("errorTags") or [],
                "independentAttempts": frontmatter.get("independentAttempts"),
                "isTemplate": relative.startswith(TEMPLATE_PREFIX),
            }
    return docs


def main() -> None:
    docs = collect_docs()
    problems_path = SOURCE_DIR / "problems.json"
    if not problems_path.exists():
        raise FileNotFoundError(f"缺少官方题面事实源：{problems_path}")
    problems_payload = json.loads(problems_path.read_text(encoding="utf-8"))
    problem_bank_views = load_problem_bank_views(problems_payload)
    analysis_experiments = build_experiment_payload()
    fact_bank = build_fact_bank(
        problems_payload,
        docs,
        problem_bank_views,
        analysis_experiments,
    )
    manifest = build_manifest(docs, fact_bank)
    search_index = build_search_index(docs, fact_bank)
    copy_site_files()
    write_json(OUTPUT_DIR / "assets" / "manifest.json", manifest)
    write_json(OUTPUT_DIR / "assets" / "search.json", search_index)
    write_json(OUTPUT_DIR / "assets" / "fact-bank.json", fact_bank)
    write_json(
        OUTPUT_DIR / "assets" / "analysis-experiments.json",
        analysis_experiments,
    )
    print(
        f"Built {len(docs)} documents into {OUTPUT_DIR} "
        f"({manifest['stats']['problems']} problems, "
        f"{fact_bank['stats']['records']} fact records, {output_size(OUTPUT_DIR)})."
    )


def output_size(path: Path) -> str:
    total = sum(item.stat().st_size for item in path.rglob("*") if item.is_file())
    if total >= 1024 * 1024:
        return f"{total / 1024 / 1024:.1f} MB"
    return f"{total / 1024:.0f} KB"


if __name__ == "__main__":
    main()
