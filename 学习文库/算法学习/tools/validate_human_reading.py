#!/usr/bin/env python3
"""Validate the beginner-first seven-stage, nine-handoff derivation contract."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]

STANDARD = REPO_ROOT / "LeetCode-系统复习" / "05-单题流程" / "单题推导标准卡.md"
PROTOCOL = (
    REPO_ROOT
    / "LeetCode-系统复习"
    / "07-分析法实验"
    / "题库与题解生产协议-v2.md"
)
TEMPLATE = REPO_ROOT / "LeetCode-系统复习" / "99-Skill" / "非压缩题解模板.md"
HUMAN_GUIDE = (
    REPO_ROOT / "LeetCode-系统复习" / "05-单题流程" / "人类推导样板与评分.md"
)
READING_GUIDE = (
    REPO_ROOT / "LeetCode-系统复习" / "05-单题流程" / "人类读题与算法确认.md"
)
DEMO = REPO_ROOT / "LeetCode-系统复习" / "05-单题流程" / "小白读题现场示范.md"
REAL_PROBLEM_TEMPLATE = (
    REPO_ROOT / "学习文库" / "算法学习" / "99-模板" / "题解.md"
)
TWO_SUM = (
    REPO_ROOT
    / "学习文库"
    / "算法学习"
    / "题目"
    / "数组与哈希"
    / "1-Two-Sum.md"
)
CONTAINER = (
    REPO_ROOT
    / "学习文库"
    / "算法学习"
    / "题目"
    / "双指针"
    / "11-Container-With-Most-Water.md"
)
COIN_CHANGE = (
    REPO_ROOT
    / "学习文库"
    / "算法学习"
    / "题目"
    / "动态规划"
    / "322-Coin-Change.md"
)
DAILY_TEMPERATURES = (
    REPO_ROOT
    / "学习文库"
    / "算法学习"
    / "题目"
    / "单调结构"
    / "739-Daily-Temperatures.md"
)
REPO_SKILL = (
    REPO_ROOT
    / "LeetCode-系统复习"
    / "99-Skill"
    / "leetcode-steady-java-SKILL.md"
)
SITE_APP = REPO_ROOT / "site" / "assets" / "app.js"
AGENTS = REPO_ROOT / "学习文库" / "算法学习" / "AGENTS.md"
T0_README = REPO_ROOT / "学习文库" / "算法学习" / "建模专题" / "README.md"
T0_MIGRATION = (
    REPO_ROOT / "学习文库" / "算法学习" / "建模专题" / "T0旧文迁移边界.md"
)
WORKBENCH = (
    REPO_ROOT
    / "学习文库"
    / "算法学习"
    / "学习看板"
    / "单题复习工作台.md"
)
ALGORITHM_README = REPO_ROOT / "学习文库" / "算法学习" / "README.md"

CHECKED_DOCUMENTS = [
    STANDARD,
    TEMPLATE,
    HUMAN_GUIDE,
    DEMO,
    REAL_PROBLEM_TEMPLATE,
    TWO_SUM,
    CONTAINER,
    COIN_CHANGE,
    DAILY_TEMPERATURES,
    REPO_SKILL,
]

EXPECTED_MIN_CHAINS = {
    STANDARD: 1,
    TEMPLATE: 1,
    HUMAN_GUIDE: 4,
    DEMO: 1,
    REAL_PROBLEM_TEMPLATE: 1,
    TWO_SUM: 1,
    CONTAINER: 1,
    COIN_CHANGE: 1,
    DAILY_TEMPERATURES: 1,
}

HANDOFF_FIELDS = [
    "本步由上一份证据逼出的疑问",
    "为什么这个疑问现在才出现",
    "纸上实际做了什么",
    "做完后新增了什么证据",
    "这份证据只能说明什么",
    "它还不能说明什么",
    "因此下一问只能是什么",
    "回答它需要什么证据",
    "如果答不出，退回哪里",
]

HANDOFF_FIELD_KEYS = [
    "question",
    "whyNow",
    "paper",
    "evidence",
    "only",
    "cannot",
    "nextQuestion",
    "nextEvidence",
    "returnTo",
]

LIVE_GENERATION_FIELDS = [
    "现场类型：",
    "上一份证据：",
    "它已经能回答：",
    "它仍然不能回答：",
    "本步由上一份证据逼出的疑问：",
    "纸上动作：",
    "新增证据：",
    "新增证据仍不能回答：",
    "证据不足退回：",
]

LIVE_FIRST_PREVIOUS_EVIDENCE = (
    "原题、示例和返回要求已经分开，范围、标签和题解仍遮住"
)

NARRATIVE_TYPES = ["现场推导", "事后重建", "事后校验"]

OBJECT_TABLE_FIELDS = [
    "题目对象",
    "值和状态",
    "身份由什么决定",
    "位置或时间",
    "从何时有效到何时失效",
    "和谁发生关系",
    "最终要得到什么",
]

FIRST_CHANGE_FIELDS = [
    "谁发生变化：",
    "触发事件：",
    "变化前：",
    "变化后：",
    "答案确定时刻：",
    "为什么不是更早或更晚：",
]

EXPANDED_STATEMENT_FIELDS = [
    "原句（不改写）：",
    "代词指向：",
    "谁在做事、手里有什么：",
    "第一步：",
    "重复动作：",
    "动作改变或停止：",
    "最后交回：",
    "忽略会错在：",
    "来源：",
]

EXPANDED_STATEMENT_COMPOSED_FIELD = "合成可执行过程："
EXPANDED_STATEMENT_FIRST_CHANGE = (
    "第一次变化；数据范围之前：谁因哪个事件改变状态，答案何时确定？"
)
EXPANDED_STATEMENT_SECOND_CHANGE = (
    "第二次变化；数据范围之后：哪份信息重复查询、失效、复用或必须保序？"
)
SOURCE_KIND_TERMS = ["事实", "推论", "推测"]

BEGINNER_CAUSAL_COLUMNS = [
    "当前证据",
    "还缺什么",
    "小白此刻会自然问",
    "纸上动作",
    "做完新增什么证据",
    "此刻仍不能做什么",
]

DERIVATION_MODE_TERMS = [
    "现场推导",
    "事后重建",
    "事后校验",
]

RETROSPECTIVE_CHECK_QUESTIONS = [
    "当前结论依据哪份上一阶段产物？",
    "删除这份产物后，下一问是否仍会存在？",
    "方法名最早允许出现在哪里？",
    "哪些句子属于越级？",
]

DIRECTION_FUNNEL_TERMS = [
    "算法方向收窄漏斗",
    "范围只缩圈，不点名",
    "事实句",
    "假设句",
    "确认句",
]

SHARED_CONTRACT_DOCUMENTS = [
    STANDARD,
    TEMPLATE,
    REAL_PROBLEM_TEMPLATE,
    REPO_SKILL,
    AGENTS,
    WORKBENCH,
]

STRUCTURED_CONTRACT_DOCUMENTS = [
    STANDARD,
    TEMPLATE,
    REAL_PROBLEM_TEMPLATE,
    REPO_SKILL,
]

STALE_CONTRACT_PHRASES = [
    "每个结论只回答四件事",
    "只写四行",
    "我刚得到：",
    "答案产生时刻",
    "六列对象表",
    "三句话现场交接",
    "题目凭什么允许此刻停止",
    "它还不能说明：",
    "现场五句",
    "我现在只能确认",
    "它还不够回答",
    "因此现在只做",
    "做完必须多出的证据",
    "证据不足就退回",
    "自然可达六项",
    "六项自然可达",
    "六个检查",
    "6 项自然可达",
    "自然可达六项",
]

CANDIDATE_PATTERNS = [
    re.compile(pattern)
    for pattern in [
        r"哈希表",
        r"哈希",
        r"HashMap",
        r"\bMap\b",
        r"单调栈",
        r"\bStack\b",
        r"\bQueue\b",
        r"ArrayDeque",
        r"\bDeque\b",
        r"优先队列",
        r"双指针",
        r"动态规划",
        r"滑动窗口",
        r"回溯",
        r"二分查找",
        r"二分搜索",
        r"堆",
    ]
]

CANDIDATE_ZONE_FIELDS = [
    "范围后想到的方向：",
    "它可能消除的重复或失效工作：",
    "它依赖的题目条件：",
    "最坏预算是否允许：",
    "目前仍缺少什么过程证据：",
    "它还不能被选为主方向，因为：",
]

EARLY_SELECTION_PATTERNS = [
    re.compile(r"(?:所以|因此|于是)[^。；！？\n]{0,12}(?:选择|采用|使用|就用)"),
    re.compile(r"(?:决定|确定)[^。；，,:：！？\n]{0,8}(?:选择|采用|使用)"),
    re.compile(r"(?:最终方向|主方向)(?:就)?(?:是|选)"),
]

SLOW_PROCESS_PREMATURE_PATTERNS = [
    re.compile(
        r"(?:<=|≤|>=|≥)\s*(?:10\s*\^?\s*\d+|\d{3,})"
    ),
    re.compile(
        r"(?:10\s*\^?\s*\d+|\d{3,})\s*(?:<=|≤|>=|≥)"
    ),
    re.compile(r"\b\d+(?:\.\d+)?\s*[eE]\s*\d+\b"),
    re.compile(r"\bn\s*=\s*\d{3,}\b", re.IGNORECASE),
    re.compile(
        r"(?:最多|至多|不超过)\s*"
        r"(?:(?:10\s*\^\s*\d+|\d{3,})|"
        r"[一二两三四五六七八九十百千万亿]*(?:十|百|千|万|亿)"
        r"[一二两三四五六七八九十百千万亿]*\s*"
        r"(?:个|种|条|次|轮|位|项|名|级|倍))"
    ),
    re.compile(
        r"(?:最大输入|最大规模|最大长度|最大数量|上限|最大)\s*"
        r"(?:是|为|[:：])?\s*"
        r"(?:(?:10\s*\^\s*\d+|\d{3,})|"
        r"[一二两三四五六七八九十百千万亿]*(?:十|百|千|万|亿)"
        r"[一二两三四五六七八九十百千万亿]*\s*"
        r"(?:个|种|条|次|轮|位|项|名|级|倍))"
    ),
    re.compile(
        r"(?:约|大约)\s*[一二两三四五六七八九十百千万亿]+"
        r"(?:\s*万|\s*亿)?\s*次"
    ),
    re.compile(r"\bO\s*\("),
    re.compile(
        r"官方约束\s*(?:是|为|[:：])|数据范围\s*(?:是|为|[:：])|"
        r"最坏[^\n]{0,20}(?:约|大约|是|为)?[^\n]{0,12}"
        r"(?:\d+|n\s*\(|n\s*\^)|"
        r"(?:约|大约)\s*\d[\d,]*\s*(?:亿|万)?\s*次|"
        r"复杂度\s*(?:是|为|约|达到)\s*O|"
        r"(?:平方|线性|对数|指数)级"
    ),
]

SLOW_PROCESS_EVIDENCE_TERMS = [
    "逐行",
    "手算",
    "人工过程",
    "最小完整例子",
    "步骤",
]

SECOND_CHANGE_PROCESS_TERMS = [
    "交接 4",
    "同一条",
    "同一过程",
    "同一输入",
    "最小例子",
    "回到过程",
    "重看",
]

SECOND_CHANGE_BUDGET_TERMS = [
    "预算",
    "代价",
    "最坏",
    "复杂度",
    "太贵",
    "超预算",
]

SECOND_CHANGE_EVENT_TERMS = [
    "重复",
    "失效",
    "复用",
    "顺序",
    "保序",
    "过期",
    "作废",
    "再次",
]

SECOND_CHANGE_OPERATION_TERMS = [
    "加入",
    "插入",
    "查询",
    "读取",
    "删除",
    "结算",
    "取极值",
    "恢复",
    "保序",
    "排除",
    "淘汰",
    "移动",
]

DIRECTION_COMPARISON_TERM_GROUPS = [
    ["候选"],
    ["支持", "能承担", "能按", "能保存", "能满足", "能证明", "符合", "吻合"],
    ["缺少", "缺口", "丢失", "不能", "无法", "不够"],
    ["失效", "丢失", "改变", "不能", "无法", "不满足", "会错"],
    ["代价", "时间", "空间", "维护", "平方级", "线性级", "O("],
]

STALE_APP_PATTERNS = [
    "HUMAN_ACCEPTANCE_STANDARD",
    "问题 3",
    "问题 4",
    "问题 3 -> 问题 4",
    "7 个阶段 · 3 条硬规则",
    "八问",
    "8 个问题",
    "范围不能直接点名任何具体方法或结构",
    "不能出现具体方法或结构名称",
    "现场五句",
    "现场 · 5 句",
    "自然可达六项",
    "六项自然可达",
    "6 项自然可达",
    "小白自然可达六项",
]

HUMAN_ACCEPTANCE_COLUMNS = [
    "进入条件（上一份证据）",
    "本步唯一任务",
    "通过时必须留下",
    "仍禁止出现",
    "说不通退回",
]

HUMAN_ACCEPTANCE_CRITERIA = [
    "进入条件成立",
    "只做当前任务",
    "纸上产物可见",
    "结论边界清楚",
    "下一问自然出现",
    "没有越级词",
]

HUMAN_ACCEPTANCE_STATES = [
    "通过",
    "证据不足",
    "越级",
    "事实错误",
]

NATURAL_REACHABILITY_CHECK_PHRASES = [
    "上一份证据真的存在吗？",
    "当前疑问确实由这份证据的缺口逼出吗？",
    "删掉上一份证据，这一问会消失吗？",
    "回答当前问题只用了当时可见的信息吗？",
    "方法名最早出现在哪里？",
    "新增证据的边界说清了吗？",
    "换掉一个最小条件，最早从哪里失效？",
]

NATURAL_REACHABILITY_SHARED_TERMS = [
    "上一份证据",
    "由这份证据的缺口逼出",
    "删掉上一份证据",
    "当时可见的信息",
    "纸面动作",
    "只能证明什么",
    "仍不能证明什么",
    "方法名",
    "最小条件",
]

NATURAL_REACHABILITY_EXAMPLES = [
    "两数之和要求返回原下标",
    "改成只返回两个值",
    "交接 3：值、位置和结果归属改变",
    "每日温度要求第一次“严格更高”",
    "改成“高于或等于”",
    "交接 2：动作改变和停止条件改变",
    "零钱兑换允许每种硬币无限次使用",
    "改成每种只能用一次",
    "交接 2：一次选择的后果改变",
]

KEYWORD_TRIGGER_TERMS = [
    "下标",
    "重复元素",
    "之后",
    "严格更高",
    "数值范围",
]

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
HANDOFF_RE = re.compile(r"交接\s*([1-9])")
TEXT_FENCE_RE = re.compile(
    r"(?ms)^```text[ \t]*\n(?P<body>.*?)^```[ \t]*$"
)


class ValidationError(RuntimeError):
    """Raised when a contract check fails."""


@dataclass(frozen=True)
class Handoff:
    path: Path
    index: int
    line: int
    block: str

    @property
    def location(self) -> str:
        path = display_path(self.path)
        return f"{path}:{self.line}"


def display_path(path: Path) -> Path:
    try:
        return path.relative_to(REPO_ROOT)
    except ValueError:
        return path


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValidationError(f"无法读取 {path}: {exc}") from exc


def extract_handoffs(text: str, path: Path) -> list[Handoff]:
    """Find handoff headings while ignoring example headings inside code fences."""
    records: list[tuple[int, int, str, str]] = []
    in_fence = False
    offset = 0

    for line_number, line in enumerate(text.splitlines(keepends=True), start=1):
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            offset += len(line)
            continue

        if not in_fence:
            match = HEADING_RE.match(line.rstrip("\r\n"))
            if match:
                heading = match.group(2)
                handoff = HANDOFF_RE.search(heading)
                if handoff:
                    records.append(
                        (int(handoff.group(1)), line_number, offset, heading)
                    )
        offset += len(line)

    handoffs: list[Handoff] = []
    for position, (index, line_number, start, _heading) in enumerate(records):
        end = records[position + 1][2] if position + 1 < len(records) else len(text)
        handoffs.append(
            Handoff(
                path=path,
                index=index,
                line=line_number,
                block=text[start:end],
            )
        )
    return handoffs


def complete_chains(handoffs: list[Handoff]) -> list[list[Handoff]]:
    """Return runs containing all nine indexes, even if their order is wrong."""
    runs: list[list[Handoff]] = []
    current: list[Handoff] = []

    for handoff in handoffs:
        if handoff.index == 1:
            if current:
                runs.append(current)
            current = [handoff]
        elif current:
            current.append(handoff)

    if current:
        runs.append(current)

    expected = set(range(1, 10))
    return [
        run
        for run in runs
        if len(run) == 9 and {handoff.index for handoff in run} == expected
    ]


def validate_handoff_sequence(chain: list[Handoff]) -> None:
    indexes = [handoff.index for handoff in chain]
    expected = list(range(1, 10))
    if indexes != expected:
        path = display_path(chain[0].path)
        raise ValidationError(
            f"{path} 的交接顺序错误：期望 {expected}，实际 {indexes}"
        )


def validate_handoff_fields(handoff: Handoff) -> None:
    missing = [field for field in HANDOFF_FIELDS if field not in handoff.block]
    if missing:
        raise ValidationError(
            f"{handoff.location} 交接 {handoff.index} 缺少字段："
            + "、".join(missing)
        )


def missing_markers(text: str, markers: list[str]) -> list[str]:
    return [marker for marker in markers if marker not in text]


def extract_live_generation_cards(text: str) -> list[str]:
    """Return fenced text cards that explicitly declare a narrative type."""
    return [
        match.group("body")
        for match in TEXT_FENCE_RE.finditer(text)
        if "现场类型：" in match.group("body")
    ]


def parse_live_generation_card(card: str, label: str) -> dict[str, str]:
    """Validate one nine-field live card and return its field values."""
    matches: list[tuple[int, str, str]] = []
    for field in LIVE_GENERATION_FIELDS:
        field_matches = list(
            re.finditer(
                rf"(?m)^{re.escape(field)}[ \t]*(?P<value>[^\n]*)$",
                card,
            )
        )
        if not field_matches:
            raise ValidationError(f"{label} 缺少现场字段：{field}")
        if len(field_matches) > 1:
            raise ValidationError(f"{label} 的现场字段重复：{field}")
        match = field_matches[0]
        value = match.group("value").strip()
        if not value:
            raise ValidationError(f"{label} 的现场字段为空：{field}")
        matches.append((match.start(), field, value))

    ordered_fields = [field for _position, field, _value in sorted(matches)]
    if ordered_fields != LIVE_GENERATION_FIELDS:
        raise ValidationError(
            f"{label} 的现场字段顺序错误：期望 {LIVE_GENERATION_FIELDS}，"
            f"实际 {ordered_fields}"
        )

    narrative_type = matches[0][2]
    if narrative_type not in NARRATIVE_TYPES:
        raise ValidationError(
            f"{label} 的现场类型只能是"
            + "、".join(NARRATIVE_TYPES)
            + f"：{narrative_type}"
        )
    if narrative_type == "事后重建" and "真正的原话疑问" in card:
        raise ValidationError(
            f"{label} 是事后重建，不能冒充“真正的原话疑问”"
        )
    return {field: value for _position, field, value in sorted(matches)}


def validate_live_generation_card(card: str, label: str) -> None:
    """Validate one nine-field live card, including field order and uniqueness."""
    parse_live_generation_card(card, label)


def diagnostic_values(handoff: Handoff) -> dict[str, str]:
    match = next(
        (
            candidate
            for candidate in TEXT_FENCE_RE.finditer(handoff.block)
            if all(f"{field}：" in candidate.group("body") for field in HANDOFF_FIELDS)
        ),
        None,
    )
    if match is None:
        raise ValidationError(
            f"{handoff.location} 交接 {handoff.index} 找不到完整九字段诊断卡"
        )
    body = match.group("body")
    values: dict[str, str] = {}
    for field in HANDOFF_FIELDS:
        field_match = re.search(
            rf"(?m)^{re.escape(field)}：(?P<value>.*)$", body
        )
        values[field] = field_match.group("value").strip() if field_match else ""
    return values


def validate_handoff_live_generation_card(handoff: Handoff) -> None:
    cards = extract_live_generation_cards(handoff.block)
    if len(cards) != 1:
        raise ValidationError(
            f"{handoff.location} 交接 {handoff.index} 必须且只能有一张"
            f"独立 text 现场卡，实际 {len(cards)} 张"
        )
    validate_live_generation_card(
        cards[0], f"{handoff.location} 交接 {handoff.index}"
    )


def validate_live_handoff_chain(
    chain: list[Handoff],
    *,
    allow_instructional_template: bool = False,
) -> None:
    """Validate live evidence continuity across one complete 1-9 chain."""
    previous_diagnostic: dict[str, str] | None = None
    for handoff in chain:
        cards = extract_live_generation_cards(handoff.block)
        if len(cards) != 1:
            raise ValidationError(
                f"{handoff.location} 交接 {handoff.index} 必须且只能有一张"
                f"独立 text 现场卡，实际 {len(cards)} 张"
            )

        label = f"{handoff.location} 交接 {handoff.index}"
        live = parse_live_generation_card(cards[0], label)
        if not allow_instructional_template:
            weak_fields = [
                field
                for field, value in live.items()
                if "______" in value
                or "填写时" in value
                or value.strip() in {"待填写", "略", "同上"}
            ]
            if weak_fields:
                raise ValidationError(
                    f"{label} 的现场证据仍是占位文本："
                    + "、".join(weak_fields)
                )

        if previous_diagnostic is None:
            if live["上一份证据："] != LIVE_FIRST_PREVIOUS_EVIDENCE:
                raise ValidationError(
                    f"{label} 的第一份现场证据没有从固定读题起点出发："
                    f"{live['上一份证据：']}"
                )
        else:
            expected_previous = {
                "上一份证据：": previous_diagnostic["做完后新增了什么证据"],
                "它已经能回答：": previous_diagnostic["这份证据只能说明什么"],
                "它仍然不能回答：": previous_diagnostic["它还不能说明什么"],
            }
            for field, expected in expected_previous.items():
                if live[field] != expected:
                    raise ValidationError(
                        f"{label} 的“{field.rstrip('：')}”与上一交接不一致："
                        f"期望“{expected}”，实际“{live[field]}”"
                    )

        if not allow_instructional_template:
            current = diagnostic_values(handoff)
            expected_current = {
                "本步由上一份证据逼出的疑问：": current[
                    "本步由上一份证据逼出的疑问"
                ],
                "纸上动作：": current["纸上实际做了什么"],
                "新增证据：": current["做完后新增了什么证据"],
                "新增证据仍不能回答：": current["它还不能说明什么"],
                "证据不足退回：": current["如果答不出，退回哪里"],
            }
            mismatched = [
                field.rstrip("：")
                for field, expected in expected_current.items()
                if live[field] != expected
            ]
            if mismatched:
                raise ValidationError(
                    f"{label} 的现场卡与诊断卡不一致："
                    + "、".join(mismatched)
                )

        previous_diagnostic = diagnostic_values(handoff)


def validate_live_generation_cards(text: str, label: str) -> None:
    cards = extract_live_generation_cards(text)
    if not cards:
        raise ValidationError(f"{label} 缺少独立 text 现场卡")
    for index, card in enumerate(cards, start=1):
        validate_live_generation_card(card, f"{label} 现场卡 {index}")


def validate_nine_field_contract(text: str, label: str) -> None:
    missing = missing_markers(text, [f"{field}：" for field in HANDOFF_FIELDS])
    if missing:
        raise ValidationError(
            f"{label} 缺少完整九字段：" + "、".join(missing)
        )
    if "它还不能说明：" in text:
        raise ValidationError(f"{label} 的九字段名称不完整：它还不能说明：")


def validate_object_table_contract(text: str, label: str) -> None:
    missing = missing_markers(text, OBJECT_TABLE_FIELDS)
    if missing:
        raise ValidationError(
            f"{label} 的对象表缺少列：" + "、".join(missing)
        )


def validate_first_change_contract(text: str, label: str) -> None:
    missing = missing_markers(text, FIRST_CHANGE_FIELDS)
    if missing:
        raise ValidationError(
            f"{label} 的第一次变化缺少字段：" + "、".join(missing)
        )


def validate_expanded_statement_contract(text: str, label: str) -> None:
    required = EXPANDED_STATEMENT_FIELDS + [EXPANDED_STATEMENT_COMPOSED_FIELD]
    missing = missing_markers(text, required)
    if missing:
        raise ValidationError(
            f"{label} 的阶段 2 扩写缺少字段：" + "、".join(missing)
        )

    source_values = re.findall(r"(?m)^来源：([^\n]+)$", text)
    if not source_values:
        raise ValidationError(f"{label} 的阶段 2 扩写没有来源记录")
    for value in source_values:
        if not any(term in value for term in SOURCE_KIND_TERMS):
            raise ValidationError(
                f"{label} 的阶段 2 来源只能标为事实、推论或推测：{value.strip()}"
            )

    missing_changes = missing_markers(
        text,
        [
            EXPANDED_STATEMENT_FIRST_CHANGE,
            EXPANDED_STATEMENT_SECOND_CHANGE,
        ],
    )
    if missing_changes:
        raise ValidationError(
            f"{label} 的阶段 2 缺少固定变化观察位置："
            + "、".join(missing_changes)
        )

    first_position = text.index(EXPANDED_STATEMENT_FIRST_CHANGE)
    second_position = text.index(EXPANDED_STATEMENT_SECOND_CHANGE)
    if first_position >= second_position:
        raise ValidationError(
            f"{label} 的阶段 2 两次变化位置错位："
            "必须先标第一次变化，再标第二次变化"
        )


def validate_beginner_causal_table(text: str, label: str) -> None:
    heading = "## 小白现场原话：每一步为什么自然产生"
    start = text.find(heading)
    if start < 0:
        raise ValidationError(f"{label} 缺少小白现场因果表")
    end = text.find("\n## ", start + len(heading))
    section = text[start:] if end < 0 else text[start:end]

    header = next(
        (
            line
            for line in section.splitlines()
            if line.startswith("| 当前证据 |")
        ),
        None,
    )
    if header is None:
        raise ValidationError(f"{label} 的小白现场因果表缺少标准表头")

    cells = [cell.strip() for cell in header.strip().strip("|").split("|")]
    missing = missing_markers(header, BEGINNER_CAUSAL_COLUMNS)
    if len(cells) != len(BEGINNER_CAUSAL_COLUMNS) or missing:
        raise ValidationError(
            f"{label} 的小白现场因果表必须正好有六列："
            + "、".join(BEGINNER_CAUSAL_COLUMNS)
        )


def validate_candidate_contract(text: str, label: str) -> None:
    missing = missing_markers(text, CANDIDATE_ZONE_FIELDS)
    if missing:
        raise ValidationError(
            f"{label} 的待验证方向缺少字段：" + "、".join(missing)
        )


def validate_keyword_trigger_contract(text: str, label: str) -> None:
    heading = "## 题面关键词只触发问题，不触发算法"
    start = text.find(heading)
    if start < 0:
        raise ValidationError(f"{label} 缺少题面关键词触发表")
    end = text.find("\n## ", start + len(heading))
    section = text[start:] if end < 0 else text[start:end]

    missing = missing_markers(section, KEYWORD_TRIGGER_TERMS)
    if missing:
        raise ValidationError(
            f"{label} 的关键词触发表没有覆盖：" + "、".join(missing)
        )
    compact_section = re.sub(r"\s+", "", section)
    for marker in ("忽略它具体会错在哪", "关键词本身不能证明算法方向"):
        if marker not in section and marker not in compact_section:
            raise ValidationError(f"{label} 的关键词表缺少边界：{marker}")


def validate_natural_reachability_contract(
    text: str,
    label: str,
    *,
    require_examples: bool = False,
) -> None:
    heading = "### 小白自然可达验收（不新增阶段）"
    start = text.find(heading)
    if start < 0:
        raise ValidationError(f"{label} 缺少小白自然可达验收")

    end = text.find("\n### ", start + len(heading))
    section = text[start:] if end < 0 else text[start:end]

    missing_checks = missing_markers(
        section, NATURAL_REACHABILITY_CHECK_PHRASES
    )
    if missing_checks:
        raise ValidationError(
            f"{label} 的自然可达七项检查缺少："
            + "、".join(missing_checks)
        )
    if "不改变七阶段、九交接" not in section:
        raise ValidationError(f"{label} 没有说明自然可达检查不新增阶段")
    if "没有发生转折" not in section:
        raise ValidationError(f"{label} 没有禁止补造“我一开始以为”")

    if require_examples:
        missing_examples = missing_markers(
            section, NATURAL_REACHABILITY_EXAMPLES
        )
        if missing_examples:
            raise ValidationError(
                f"{label} 的最小条件替换示例缺少："
                + "、".join(missing_examples)
            )


def validate_human_acceptance_contract(text: str, label: str) -> None:
    heading = "## 人类解题验收标准"
    start = text.find(heading)
    if start < 0:
        raise ValidationError(f"{label} 缺少人类解题验收标准")

    criteria_start = text.find("### 一个交接算通过，要先满足下面六项", start)
    if criteria_start < 0:
        raise ValidationError(f"{label} 缺少六项同时满足条件")

    table = text[start:criteria_start]
    missing_columns = missing_markers(table, HUMAN_ACCEPTANCE_COLUMNS)
    if missing_columns:
        raise ValidationError(
            f"{label} 的九次交接验收表缺少列：" + "、".join(missing_columns)
        )

    rows = [
        line
        for line in table.splitlines()
        if re.match(r"^\|\s*[1-9]\.\s", line)
    ]
    expected_indexes = [str(index) for index in range(1, 10)]
    actual_indexes = [
        match.group(1)
        for line in rows
        if (match := re.match(r"^\|\s*([1-9])\.\s", line))
    ]
    if actual_indexes != expected_indexes:
        raise ValidationError(
            f"{label} 的验收表必须完整覆盖交接 1 到 9，"
            f"实际为 {actual_indexes}"
        )

    for line in rows:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6 or any(not cell for cell in cells):
            raise ValidationError(
                f"{label} 的验收行字段不完整：{line}"
            )

    states_start = text.find("### 验收状态", criteria_start)
    if states_start < 0:
        raise ValidationError(f"{label} 缺少验收状态")
    states_end = text.find("\n三条硬规则", states_start)
    criteria = text[criteria_start:states_start]
    states = text[states_start:] if states_end < 0 else text[states_start:states_end]

    missing_criteria = missing_markers(criteria, HUMAN_ACCEPTANCE_CRITERIA)
    if missing_criteria:
        raise ValidationError(
            f"{label} 的六项同时满足条件缺少："
            + "、".join(missing_criteria)
        )
    missing_states = missing_markers(states, HUMAN_ACCEPTANCE_STATES)
    if missing_states:
        raise ValidationError(
            f"{label} 的验收状态缺少：" + "、".join(missing_states)
        )
    if "六项交接条件与七项自然可达检查全部满足" not in states:
        raise ValidationError(
            f"{label} 的通过状态没有同时要求交接六项和自然可达七项"
        )

    validate_natural_reachability_contract(
        text, label, require_examples=True
    )


def validate_demo_acceptance_contract(text: str, label: str) -> None:
    if "## 每日温度的关键词触发记录" not in text:
        raise ValidationError(f"{label} 缺少关键词触发记录")
    demo_terms = ["之后", "第一个", "严格更高", "几天后", "temperatures.length"]
    missing = missing_markers(text, demo_terms)
    if missing:
        raise ValidationError(
            f"{label} 的关键词现场记录缺少：" + "、".join(missing)
        )
    if "## 这份示范怎样验收" not in text:
        raise ValidationError(f"{label} 缺少示范验收说明")
    missing_states = missing_markers(text, HUMAN_ACCEPTANCE_STATES)
    if missing_states:
        raise ValidationError(
            f"{label} 的示范验收没有覆盖状态：" + "、".join(missing_states)
        )


def candidate_hits(text: str) -> list[str]:
    hits: list[str] = []
    for pattern in CANDIDATE_PATTERNS:
        matches = pattern.findall(text)
        if matches:
            hits.extend(str(match) for match in matches)
    return sorted(set(hits))


def extract_candidate_zone(block: str) -> tuple[int, int, str] | None:
    """Return the marked candidate-zone span and body inside handoff 6."""
    lines = block.splitlines(keepends=True)
    offset = 0
    for position, line in enumerate(lines):
        heading = HEADING_RE.match(line.rstrip("\r\n"))
        if not heading or "待验证方向" not in heading.group(2):
            offset += len(line)
            continue

        start = offset
        heading_level = len(heading.group(1))
        end = len(block)
        nested_offset = offset + len(line)
        for nested_line in lines[position + 1 :]:
            nested_heading = HEADING_RE.match(nested_line.rstrip("\r\n"))
            if nested_heading and len(nested_heading.group(1)) <= heading_level:
                end = nested_offset
                break
            nested_offset += len(nested_line)
        return start, end, block[start:end]
    return None


def validate_candidate_zone(handoff: Handoff) -> str | None:
    hits = candidate_hits(handoff.block)
    zone = extract_candidate_zone(handoff.block)

    if hits and zone is None:
        raise ValidationError(
            f"{handoff.location} 交接 6 的候选没有放进"
            "“范围后的待验证方向（未获证明资格）”："
            + "、".join(hits)
        )
    if zone is None:
        return None

    start, end, body = zone
    outside_hits = candidate_hits(handoff.block[:start] + handoff.block[end:])
    if outside_hits:
        raise ValidationError(
            f"{handoff.location} 交接 6 的待验证区之外泄漏候选："
            + "、".join(outside_hits)
        )

    missing = [field for field in CANDIDATE_ZONE_FIELDS if field not in body]
    if missing:
        raise ValidationError(
            f"{handoff.location} 待验证方向缺少证据字段："
            + "、".join(missing)
        )
    return body


def validate_data_range_zone(handoff: Handoff) -> None:
    if handoff.index != 6:
        return

    required_ideas = ("约束", "范围", "预算", "复杂度", "最坏")
    if not any(idea in handoff.block for idea in required_ideas):
        raise ValidationError(
            f"{handoff.location} 交接 6 没有留下范围或预算证据"
        )

    validate_candidate_zone(handoff)


def validate_candidate_gate(chain: list[Handoff]) -> None:
    for handoff in chain[:5]:
        hits = candidate_hits(handoff.block)
        if hits:
            raise ValidationError(
                f"{handoff.location} 交接 {handoff.index} 在交接 8 前泄漏候选："
                + "、".join(hits)
            )

    validate_data_range_zone(chain[5])

    handoff_seven = chain[6]
    hits = candidate_hits(handoff_seven.block)
    if hits:
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 还没回到过程取证就泄漏候选："
            + "、".join(hits)
        )

    for handoff in chain[:6]:
        for pattern in EARLY_SELECTION_PATTERNS:
            match = pattern.search(handoff.block)
            if match:
                raise ValidationError(
                    f"{handoff.location} 交接 {handoff.index} 提前出现选择语气："
                    f"{match.group(0)}"
                )

    handoff_eight = chain[7]
    if "候选" not in handoff_eight.block:
        raise ValidationError(
            f"{handoff_eight.location} 交接 8 没有说明候选比较或“没有形成候选”"
        )


def normalize_evidence(text: str) -> str:
    return re.sub(r"[\s，。；、,:：（）()]+", "", text)


def validate_slow_process_gate(handoff: Handoff) -> None:
    """交接 4 只能留人工过程，不能提前出现范围或预算结论。"""
    if handoff.index != 4:
        return

    for pattern in SLOW_PROCESS_PREMATURE_PATTERNS:
        match = pattern.search(handoff.block)
        if match:
            raise ValidationError(
                f"{handoff.location} 交接 4 提前出现范围、预算或复杂度证据："
                f"{match.group(0)}"
            )

    if not any(term in handoff.block for term in SLOW_PROCESS_EVIDENCE_TERMS):
        raise ValidationError(
            f"{handoff.location} 交接 4 没有留下逐行人工过程证据"
        )


def validate_second_change_gate(chain: list[Handoff]) -> None:
    """交接 7 必须带预算回到原过程并产生新事件证据。"""
    handoff_five = chain[4]
    handoff_seven = chain[6]

    if not any(
        term in handoff_seven.block for term in SECOND_CHANGE_PROCESS_TERMS
    ):
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 没有回到交接 4 的同一条过程"
        )
    if not any(
        term in handoff_seven.block for term in SECOND_CHANGE_BUDGET_TERMS
    ):
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 没有带上交接 6 的预算或代价"
        )
    if not any(
        term in handoff_seven.block for term in SECOND_CHANGE_EVENT_TERMS
    ):
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 没有留下重复、失效、"
            "复用或顺序事件的真实证据"
        )
    if not any(
        term in handoff_seven.block
        for term in SECOND_CHANGE_OPERATION_TERMS
    ):
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 没有把变化翻译成操作动词"
        )

    previous_evidence = normalize_evidence(
        diagnostic_values(handoff_five)["做完后新增了什么证据"]
    )
    current_evidence = normalize_evidence(
        diagnostic_values(handoff_seven)["做完后新增了什么证据"]
    )
    if previous_evidence and previous_evidence in current_evidence:
        raise ValidationError(
            f"{handoff_seven.location} 交接 7 复制或包了一段交接 5 的证据，"
            "没有产生第二次变化"
        )


def validate_direction_confirmation_gate(chain: list[Handoff]) -> None:
    """交接 8 必须先比较支持、缺口、失效和代价，再确认方向。"""
    handoff_eight = chain[7]
    missing = [
        group[0]
        for group in DIRECTION_COMPARISON_TERM_GROUPS
        if not any(term in handoff_eight.block for term in group)
    ]
    if missing:
        raise ValidationError(
            f"{handoff_eight.location} 交接 8 缺少方向确认证据："
            + "、".join(missing)
        )


def validate_derivation_gates(
    chain: list[Handoff],
    *,
    allow_instructional_template: bool = False,
) -> None:
    if allow_instructional_template:
        return
    validate_slow_process_gate(chain[3])
    validate_second_change_gate(chain)
    validate_direction_confirmation_gate(chain)


def validate_document(path: Path) -> int:
    text = read_text(path)
    handoffs = extract_handoffs(text, path)
    chains = complete_chains(handoffs)

    minimum = EXPECTED_MIN_CHAINS.get(path, 0)
    if len(chains) < minimum:
        raise ValidationError(
            f"{display_path(path)} 只找到 {len(chains)} 条完整 1-9 链，"
            f"至少需要 {minimum} 条"
        )

    for chain in chains:
        validate_handoff_sequence(chain)
        for handoff in chain:
            validate_handoff_fields(handoff)
            validate_handoff_live_generation_card(handoff)
            validate_data_range_zone(handoff)
            if handoff.index == 2:
                validate_expanded_statement_contract(
                    handoff.block, handoff.location
                )
        validate_live_handoff_chain(
            chain,
            allow_instructional_template=path == REAL_PROBLEM_TEMPLATE,
        )
        validate_candidate_gate(chain)
        validate_derivation_gates(
            chain,
            allow_instructional_template=path == REAL_PROBLEM_TEMPLATE,
        )

    if path == REPO_SKILL:
        for marker in ("七阶段、九次交接", "本步由上一份证据逼出的疑问", "交接 9"):
            if marker not in text:
                raise ValidationError(
                    f"{display_path(path)} 缺少九交接标记：{marker}"
                )

    return len(chains)


def extract_js_handoff_blocks(script: str) -> list[tuple[int, str]]:
    start = script.find("const HANDOFFS = [")
    end = script.find("const TWO_SUM_NINE_HANDOFF_DEMO")
    if start < 0 or end <= start:
        raise ValidationError("site/assets/app.js 找不到完整的 HANDOFFS 定义")

    source = script[start:end]
    matches = list(re.finditer(r"^\s{2}\{\s*$", source, flags=re.MULTILINE))
    blocks: list[tuple[int, str]] = []
    for position, match in enumerate(matches):
        block_end = matches[position + 1].start() if position + 1 < len(matches) else len(source)
        block = source[match.start():block_end]
        index_match = re.search(r'index:\s*"(0[1-9])"', block)
        if index_match:
            blocks.append((int(index_match.group(1)), block))
    return blocks


def extract_js_array(script: str, name: str) -> str:
    start = script.find(f"const {name} = [")
    if start < 0:
        raise ValidationError(f"site/assets/app.js 找不到 {name}")
    end = script.find("\n];", start)
    if end < 0:
        raise ValidationError(f"site/assets/app.js 的 {name} 没有结束")
    return script[start : end + len("\n];")]


def count_top_level_js_objects(array_source: str) -> int:
    return len(re.findall(r"^\s{2}\{\s*$", array_source, flags=re.MULTILINE))


def validate_beginner_question_structure(
    source: str,
    label: str,
    expected_terms: list[str] | None = None,
) -> None:
    count = count_top_level_js_objects(source)
    if count != 9:
        raise ValidationError(f"{label} 必须正好有 9 项，实际 {count} 项")

    required_order = ["对象", "最笨", "第一次变化", "数据范围", "带着预算"]
    positions = [source.find(word) for word in required_order]
    if any(position < 0 for position in positions) or positions != sorted(positions):
        raise ValidationError(
            f"{label} 必须按“读题 → 扩写 → 对象 → 笨过程 → "
            "第一次变化 → 数据范围 → 带预算重复取证”展开"
        )

    if expected_terms:
        positions = [source.find(term) for term in expected_terms]
        if any(position < 0 for position in positions) or positions != sorted(positions):
            raise ValidationError(
                f"{label} 必须按九问顺序排列，实际缺少或错序："
                + "、".join(expected_terms)
            )


def validate_site_stage_gate(script: str) -> None:
    """Ensure problem details render only the selected stage."""
    stages = extract_js_array(script, "BANK_STAGES")
    if count_top_level_js_objects(stages) != 7:
        raise ValidationError("题库详情必须正好有 7 个展示阶段")

    expected_labels = [
        "原题事实",
        "人话扩写",
        "对象、慢过程、第一次变化",
        "数据范围与预算",
        "第二次变化",
        "候选比较与方向确认",
        "状态、顺序、不变量、代码和反例",
    ]
    label_positions = [stages.find(f'label: "{label}"') for label in expected_labels]
    if any(position < 0 for position in label_positions) or label_positions != sorted(
        label_positions
    ):
        raise ValidationError("题库详情的七阶段名称缺失或顺序错误")

    required_route_markers = [
        'state.bankStage = normalizeBankStage(query.get("stage"));',
        'params.set("stage", String(normalizedStage));',
        "${renderBankStageContent(record, stage, experiment)}",
        'state.bankDetailActive = Boolean(selected);',
        '"bank-stage-focus",',
        'state.bankDetailActive && (state.bankStage < 6 || state.bankMode === "blind")',
    ]
    missing_route = missing_markers(script, required_route_markers)
    if missing_route:
        raise ValidationError(
            "题库详情没有按 stage 参数门控渲染：" + "、".join(missing_route)
        )

    route_source = extract_js_function_source(script, "route")
    if 'document.body.classList.remove("bank-stage-focus");' not in route_source:
        raise ValidationError("离开单题详情的读题阶段后没有恢复知识导航")

    sidebar = extract_js_function_source(script, "renderSidebar")
    for marker in ("sidebar-stage-hold", "知识导航到方向确认后再展开"):
        if marker not in sidebar:
            raise ValidationError(f"读题阶段侧栏缺少知识导航门控：{marker}")

    detail = extract_js_function_source(script, "renderBankDetail")
    leaked_in_shell = [
        marker
        for marker in (
            "record.constraints",
            "record.javaTemplate",
            "record.officialHints",
            "record.solution",
            "record.officialTags",
            "record.primaryPattern",
        )
        if marker in detail
    ]
    if leaked_in_shell:
        raise ValidationError(
            "题库详情外壳提前读取了后续阶段字段：" + "、".join(leaked_in_shell)
        )

    header = extract_js_function_source(script, "renderBankDetailHeader")
    if "const showCuration = stage >= 6;" not in header:
        raise ValidationError("主分类和官方标签没有锁定到阶段 6")

    navigation = extract_js_function_source(script, "renderBankStageNavigation")
    if (
        "availableStages.includes(item.index)" not in navigation
        or "item.index <= stage" not in navigation
    ):
        raise ValidationError("阶段导航没有同时检查链内阶段与当前到达位置")

    content = extract_js_function_source(script, "renderBankStageContent")
    for marker in (
        "return renderBankStageOne(record);",
        "return renderBankStageTwo();",
        "return renderBankStageThree(record);",
        "return renderBankStageFour(record);",
        "return renderBankStageFive();",
        "return renderBankStageSix(record, experiment);",
        "return renderBankStageSeven(record);",
    ):
        if marker not in content:
            raise ValidationError(f"阶段分发缺少：{marker}")
    if content.count("return renderBankStage") != 7:
        raise ValidationError("阶段分发必须一回合一阶段，不能拼接后续内容")

    stage_one = extract_js_function_source(script, "renderBankStageOne")
    stage_two = extract_js_function_source(script, "renderBankStageTwo")
    stage_three = extract_js_function_source(script, "renderBankStageThree")
    stage_four = extract_js_function_source(script, "renderBankStageFour")
    stage_five = extract_js_function_source(script, "renderBankStageFive")
    stage_six = extract_js_function_source(script, "renderBankStageSix")
    stage_seven = extract_js_function_source(script, "renderBankStageSeven")
    experiment_compare = extract_js_function_source(script, "renderAnalysisExperiment")
    experiment_path = extract_js_function_source(script, "renderExperimentPath")
    experiment_mappings = extract_js_function_source(
        script, "renderExperimentCodeMappings"
    )
    review_extraction = extract_js_function_source(script, "renderReviewExtraction")

    early_fields = (
        "record.constraints",
        "record.complexity",
        "record.solution",
        "record.javaTemplate",
        "record.officialHints",
        "record.primaryPattern",
        "record.officialTags",
        "state.analysisExperiments",
        "codeMappings",
        "selectedReason",
        "firstSeenStage",
        "earliestFailure",
        "path.scores",
        "reviewExtraction",
    )
    for label, source in (
        ("阶段 1", stage_one),
        ("阶段 2", stage_two),
        ("阶段 3", stage_three),
    ):
        leaked = [marker for marker in early_fields if marker in source]
        if leaked:
            raise ValidationError(
                f"{label}提前渲染了后续字段：" + "、".join(leaked)
            )

    stage_two_markers = [
        "原句有没有先照抄",
        "执行者手里有什么",
        "第一步",
        "重复动作",
        "改变或停止",
        "最后交回",
        "事实、推论还是推测",
        "合成以后",
        "第一次变化",
        "第二次变化",
    ]
    missing_stage_two = missing_markers(stage_two, stage_two_markers)
    if missing_stage_two:
        raise ValidationError(
            "阶段 2 页面没有按先抄原句再扩写的顺序提问："
            + "、".join(missing_stage_two)
        )

    if "record.constraints" not in stage_four or "record.complexity" not in stage_four:
        raise ValidationError("阶段 4 没有承担数据范围和复杂度句子的渲染")
    for marker in ("record.solution", "record.javaTemplate"):
        if marker in stage_four:
            raise ValidationError(f"阶段 4 提前渲染了：{marker}")

    for marker in ("record.constraints", "record.solution", "record.javaTemplate"):
        if marker in stage_five:
            raise ValidationError(f"阶段 5 提前渲染了：{marker}")

    fact_bank_render = extract_js_function_source(script, "renderFactBank")
    for marker in (
        'selected && state.bankView === "analysis" && state.bankStage === 6',
        "loadAnalysisExperiment(selected.id)",
    ):
        if marker not in fact_bank_render:
            raise ValidationError(f"阶段 6 才加载实验数据：缺少 {marker}")
    experiment_loader = extract_js_function_source(script, "loadAnalysisExperiment")
    if "loadAnalysisExperiments()" not in experiment_loader:
        raise ValidationError("单项实验加载没有复用阶段 6 数据入口")

    if "record.solution" not in stage_six:
        raise ValidationError("阶段 6 没有在方向确认后提供题解关联")
    if "renderAnalysisExperiment(experiment" not in stage_six:
        raise ValidationError("阶段 6 没有渲染候选比较实验")
    for marker in (
        "record.constraints",
        "record.javaTemplate",
        "record.officialHints",
        "solution.codeAnchor",
    ):
        if marker in stage_six:
            raise ValidationError(f"阶段 6 提前渲染了：{marker}")

    for marker in (
        "selectedReason",
        "firstSeenStage",
        "earliestFailure",
        "EXPERIMENT_GATE_LABELS",
        "EXPERIMENT_DIMENSION_LABELS",
        "codeMappings",
        "references",
    ):
        combined = experiment_compare + experiment_path + experiment_mappings
        if marker not in combined:
            raise ValidationError(f"阶段 6 实验比较缺少：{marker}")
    if "不能证明已经理解" not in experiment_compare:
        raise ValidationError("六维评分没有声明总分不能代表理解")
    if "renderExperimentCodeMappings(selected, experiment)" not in experiment_compare:
        raise ValidationError("主方向没有接代码映射表")
    if "renderReviewExtraction(selected, experiment)" not in experiment_compare:
        raise ValidationError("主方向没有接题目级复习提取")
    for label, source in (
        ("阶段 1", stage_one),
        ("阶段 2", stage_two),
        ("阶段 3", stage_three),
        ("阶段 4", stage_four),
        ("阶段 5", stage_five),
    ):
        if "reviewExtraction" in source or "renderReviewExtraction" in source:
            raise ValidationError(f"{label}提前渲染了复习提取")
    for marker in (
        "作者准备的材料，不是本人闭卷记录",
        "extraction.selectedPath !== selected.id",
        "L0",
        "L1",
        "L2",
        "L3",
        "firstQuestion",
        "minimumHint",
        "recoveryEvidence",
        "earliestReturns",
        "commonErrors",
        "nextPaperAction",
        "userClosedBook",
        "verifiedRuntime",
    ):
        if marker not in review_extraction:
            raise ValidationError(f"复习提取缺少：{marker}")

    for marker in ("record.javaTemplate", "record.officialHints"):
        if marker not in stage_seven:
            raise ValidationError(f"阶段 7 缺少实现链内容：{marker}")
    if "record.solution" in stage_seven:
        raise ValidationError("阶段 7 不应重新打开方向选择入口")

    row = extract_js_function_source(script, "renderBankProblemRow")
    if "record.primaryPattern" in row:
        raise ValidationError("普通题库列表提前展示主分类")
    if 'const showOfficialTags = state.bankView === "tags";' not in row:
        raise ValidationError("官方标签没有限制在标签视图")


def extract_js_function_source(script: str, name: str) -> str:
    marker = f"function {name}("
    start = script.find(marker)
    if start < 0:
        raise ValidationError(f"site/assets/app.js 找不到函数 {name}")
    end = script.find("\nfunction ", start + len(marker))
    if end < 0:
        end = len(script)
    return script[start:end]


def validate_bank_stage_three_handoff(script: str) -> None:
    """Keep object, slow process, and first change as three separate screens."""
    if "bankHandoff: 3," not in script:
        raise ValidationError("阶段 3 没有默认停在交接 3")
    if "function normalizeBankHandoff(" not in script:
        raise ValidationError("阶段 3 缺少 handoff 参数规范化")

    fact_bank = extract_js_function_source(script, "renderFactBank")
    required_route = (
        'state.bankHandoff = state.bankStage === 3 ? '
        'normalizeBankHandoff(query.get("handoff")) : 3;'
    )
    if required_route not in fact_bank:
        raise ValidationError("阶段 3 没有只在当前阶段读取 handoff 参数")
    if script.count('query.get("handoff")') != 1:
        raise ValidationError("handoff 参数只能由阶段 3 的入口读取")

    href = extract_js_function_source(script, "bankHref")
    if "if (normalizedStage === 3)" not in href:
        raise ValidationError("handoff 参数没有锁定到阶段 3 链接")
    if href.count('params.set("handoff"') != 1:
        raise ValidationError("bankHref 必须且只能在一处写入 handoff")

    stage_three = extract_js_function_source(script, "renderBankStageThree")
    if "const handoff = normalizeBankHandoff(state.bankHandoff);" not in stage_three:
        raise ValidationError("阶段 3 没有按规范化后的 handoff 渲染")
    if stage_three.count("renderLiveHandoffCard(") != 1:
        raise ValidationError("阶段 3 一次只能渲染一张现场交接卡")
    indexed_cards = re.findall(r"HANDOFFS\[\s*([0-8])\s*\]", stage_three)
    if indexed_cards:
        raise ValidationError(
            "阶段 3 又用固定下标渲染了后续现场卡："
            + "、".join(f"HANDOFFS[{index}]" for index in indexed_cards)
        )
    if "HANDOFFS.slice(2, 5)" not in stage_three:
        raise ValidationError("阶段 3 缺少交接 3、4、5 的子入口")
    if "bank-stage-subnavigation" not in stage_three:
        raise ValidationError("阶段 3 缺少子导航")
    if "handoff === 4 && record.officialExamples?.length" not in stage_three:
        raise ValidationError("官方示例没有锁定到交接 4")
    for marker in (
        "record.constraints",
        "record.solution",
        "record.javaTemplate",
        "record.officialHints",
    ):
        if marker in stage_three:
            raise ValidationError(f"阶段 3 提前读取后续字段：{marker}")

    gate = extract_js_function_source(script, "renderBankStageGate")
    for marker in (
        "const handoff = stage === 3 ? normalizeBankHandoff(state.bankHandoff) : null;",
        "handoff === 3",
        "handoff === 5",
        "{ stage: 3, handoff: handoff + 1 }",
        "{ stage: 4, handoff: null }",
    ):
        if marker not in gate:
            raise ValidationError(f"阶段 3 出口没有按交接推进：缺少 {marker}")


def validate_site_handoff_placement(script: str) -> None:
    live_call = "HANDOFFS.map((handoff) => renderLiveHandoffCard(handoff)).join(\"\")"
    complete_call = (
        "HANDOFFS.map((handoff) => renderCompleteHandoffCard(handoff, "
        "{ compact: true, idPrefix: \"handoff-complete\" })).join(\"\")"
    )
    diagnostics_start = script.find('<details class="review-diagnostics">')
    diagnostics_end = script.find("</details>", diagnostics_start)
    if script.count(live_call) != 1:
        raise ValidationError("主现场必须且只能从九字段现场卡渲染九次交接")
    if script.count(complete_call) != 1:
        raise ValidationError("完整九字段必须且只能出现一次完成复盘卡")
    if diagnostics_start < 0 or diagnostics_end <= diagnostics_start:
        raise ValidationError("site/assets/app.js 找不到完成后诊断折叠区")
    complete_position = script.find(complete_call)
    if not diagnostics_start < complete_position < diagnostics_end:
        raise ValidationError("九字段完整卡被放在现场区，而不是完成后诊断区")
    live_position = script.find(live_call)
    if not 0 <= live_position < diagnostics_start:
        raise ValidationError("九字段现场卡没有出现在完成后诊断区之前")


def validate_site_app(path: Path) -> None:
    script = read_text(path)

    for stale in STALE_APP_PATTERNS:
        if stale in script:
            raise ValidationError(f"site/assets/app.js 仍残留旧标准：{stale}")

    validate_site_stage_gate(script)

    blocks = extract_js_handoff_blocks(script)
    indexes = [index for index, _block in blocks]
    if indexes != list(range(1, 10)):
        raise ValidationError(f"site/assets/app.js 的 HANDOFFS 顺序错误：{indexes}")

    for index, block in blocks:
        missing = [key for key in HANDOFF_FIELD_KEYS if f"{key}:" not in block]
        if missing:
            raise ValidationError(
                f"site/assets/app.js 交接 {index} 缺少字段："
                + "、".join(missing)
            )
        if index < 8 and index != 6:
            hits = candidate_hits(block)
            if hits:
                raise ValidationError(
                    f"site/assets/app.js 交接 {index} 在交接 8 前泄漏候选："
                    + "、".join(hits)
                )
        if index == 6:
            validate_data_range_zone(
                Handoff(path=path, index=6, line=0, block=block)
            )

    question_source = extract_js_array(script, "BEGINNER_QUESTION_CARD")
    action_source = extract_js_array(script, "BEGINNER_ACTION_STEPS")
    validate_beginner_question_structure(
        question_source,
        "九问卡",
        [
            "阶段 1",
            "阶段 2",
            "阶段 3 · 先分清对象",
            "阶段 3 · 再走最笨",
            "阶段 3 · 捕捉第一次变化",
            "阶段 4",
            "阶段 5",
            "阶段 6",
            "阶段 7",
        ],
    )
    validate_beginner_question_structure(
        action_source,
        "起步动作表",
        [
            "刚打开题",
            "直接把题干概括成",
            "对象混在一起",
            "最笨但正确",
            "第一次变化",
            "数据范围",
            "留下什么",
            "哪个候选",
            "状态和代码",
        ],
    )
    if "rangeBlocked" in script:
        raise ValidationError("site/assets/app.js 仍保留旧的范围段候选禁区字段")
    if "待验证方向" not in question_source or "六项" not in question_source:
        raise ValidationError("九问卡没有说明交接 6 的六项待验证方向")

    for pattern in STALE_CONTRACT_PHRASES:
        if pattern in script:
            raise ValidationError(f"site/assets/app.js 仍残留旧标准：{pattern}")

    live_function = extract_js_function_source(script, "renderLiveHandoffCard")
    complete_function = extract_js_function_source(
        script, "renderCompleteHandoffCard"
    )
    missing_live_fields = missing_markers(
        live_function,
        [field.rstrip("：") for field in LIVE_GENERATION_FIELDS],
    )
    if missing_live_fields:
        raise ValidationError(
            "现场交接卡缺少九字段："
            + "、".join(missing_live_fields)
        )
    missing_complete_fields = missing_markers(
        complete_function, [f"{field}" for field in HANDOFF_FIELDS]
    )
    if missing_complete_fields:
        raise ValidationError(
            "完成后的九字段卡缺少："
            + "、".join(missing_complete_fields)
        )
    if "data-live-handoff=\"true\"" not in live_function:
        raise ValidationError("现场交接卡没有 data-live-handoff 标记")
    if "data-retrospective-handoff=\"true\"" not in complete_function:
        raise ValidationError("完成后九字段卡没有 data-retrospective-handoff 标记")

    validate_site_handoff_placement(script)
    validate_bank_stage_three_handoff(script)

    acceptance_start = script.find("function renderHumanAcceptanceStandard()")
    if acceptance_start < 0:
        raise ValidationError("site/assets/app.js 缺少九交接验收渲染函数")
    acceptance_tail = script[acceptance_start : acceptance_start + 1800]
    if "HANDOFFS.map" not in acceptance_tail:
        raise ValidationError("验收卡没有从唯一 HANDOFFS 数据生成")
    if "9 次交接 · 7 项自然可达 · 3 条硬规则" not in script:
        raise ValidationError("验收标题没有同时标明九次交接、自然可达和硬规则")
    if "review-causal-path" not in script or "范围预算" not in script:
        raise ValidationError("复习页缺少从题面到算法方向的九次交接路径")
    if "const KEYWORD_TRIGGERS = [" not in script:
        raise ValidationError("复习页缺少题面关键词数据")
    if "const ACCEPTANCE_STATES = [" not in script:
        raise ValidationError("复习页缺少四种验收状态数据")
    if "const NATURAL_REACHABILITY_CHECKS = [" not in script:
        raise ValidationError("复习页缺少小白自然可达七项检查数据")
    if "const NATURAL_CONDITION_SWAPS = [" not in script:
        raise ValidationError("复习页缺少最小条件替换示例")
    if "review-keyword-main" not in script:
        raise ValidationError("复习页缺少关键词到纸面证据的主现场")
    if script.count("${renderKeywordTriggerTable()}") != 1:
        raise ValidationError("关键词触发表必须且只能在主现场渲染一次")
    if script.count("${renderAcceptanceStates()}") != 1:
        raise ValidationError("四种验收状态必须且只能渲染一次")
    if script.count("${renderNaturalReachabilityChecks()}") != 1:
        raise ValidationError("小白自然可达七项必须且只能渲染一次")

    acceptance_section_start = script.find(
        '<section class="review-chain-section" aria-label="人类解题验收标准">'
    )
    acceptance_section_end = script.find(
        "</section>", acceptance_section_start
    )
    if (
        acceptance_section_start < 0
        or acceptance_section_end <= acceptance_section_start
        or not (
            acceptance_section_start
            < script.find("${renderNaturalReachabilityChecks()}")
            < acceptance_section_end
        )
    ):
        raise ValidationError(
            "小白自然可达检查必须在人类解题验收区内渲染一次"
        )

    acceptance_function = extract_js_function_source(
        script, "renderHumanAcceptanceStandard"
    )
    missing_acceptance_labels = missing_markers(
        acceptance_function,
        ["进入条件", "本步唯一任务", "通过时必须留下", "仍禁止出现", "说不通退回"],
    )
    if missing_acceptance_labels:
        raise ValidationError(
            "验收卡缺少判定列："
            + "、".join(missing_acceptance_labels)
        )

    natural_function = extract_js_function_source(
        script, "renderNaturalReachabilityChecks"
    )
    missing_natural_data = missing_markers(
        script,
        [
            "上一份证据真的存在吗？",
            "当前疑问确实由这份证据的缺口逼出吗？",
            "删掉上一份证据，这一问会消失吗？",
            "回答当前问题只用了当时可见的信息吗？",
            "方法名最早出现在哪里？",
            "新增证据的边界说清了吗？",
            "换掉一个最小条件，最早从哪里失效？",
        ],
    )
    if missing_natural_data:
        raise ValidationError(
            "自然可达验收数据缺少：" + "、".join(missing_natural_data)
        )
    missing_natural_labels = missing_markers(
        natural_function,
        [
            "NATURAL_REACHABILITY_CHECKS.map",
            "NATURAL_CONDITION_SWAPS.map",
            "最小条件替换",
        ],
    )
    if missing_natural_labels:
        raise ValidationError(
            "自然可达验收卡缺少：" + "、".join(missing_natural_labels)
        )


def validate_maintained_guides() -> None:
    standard = read_text(STANDARD)
    missing_funnel_terms = missing_markers(standard, DIRECTION_FUNNEL_TERMS)
    if missing_funnel_terms:
        raise ValidationError(
            "单题推导标准卡缺少方向收窄契约："
            + "、".join(missing_funnel_terms)
        )
    if "小白现场原话：每一步为什么自然产生" not in standard:
        raise ValidationError("标准卡缺少小白逐步产生下一问的现场因果表")
    validate_beginner_causal_table(standard, "单题推导标准卡")
    if "### 顺序冲突时，以这条硬链为准" not in standard:
        raise ValidationError("标准卡缺少顺序冲突时优先遵守的硬链")
    if "### 现场推导、事后重建、事后校验必须分开" not in standard:
        raise ValidationError("标准卡缺少现场推导、事后重建和事后校验的边界")
    missing_modes = missing_markers(standard, DERIVATION_MODE_TERMS)
    if missing_modes:
        raise ValidationError(
            "标准卡缺少推导叙事类型：" + "、".join(missing_modes)
        )
    if "### 倒推验收再问四句" not in standard:
        raise ValidationError("标准卡缺少倒推验收四问")
    missing_questions = missing_markers(
        standard, RETROSPECTIVE_CHECK_QUESTIONS
    )
    if missing_questions:
        raise ValidationError(
            "标准卡的倒推验收缺少问题：" + "、".join(missing_questions)
        )
    if "数据范围必须放在第一次变化之后" not in standard:
        raise ValidationError("标准卡没有锁定数据范围与第一次变化的先后关系")
    if "## 网站门控：只显示当前这一步" not in standard:
        raise ValidationError("标准卡没有把网站阶段门控映射回唯一标准")
    if "后续阶段不会作为隐藏内容提前放进页面" not in standard:
        raise ValidationError("标准卡没有禁止后续阶段提前渲染")
    if "阶段 1 至 5 打开单题时，侧栏同时收起知识目录" not in standard:
        raise ValidationError("标准卡没有禁止知识目录提前暴露题型名称")
    validate_keyword_trigger_contract(standard, "单题推导标准卡")
    validate_human_acceptance_contract(standard, "单题推导标准卡")
    if "第二次变化不是把第一次变化重说一遍" not in standard:
        raise ValidationError("标准卡没有区分第一次变化和第二次变化")
    if "支持、缺口、失效条件和代价" not in standard:
        raise ValidationError("标准卡的方向确认没有要求支持、缺口、失效和代价")

    protocol = read_text(PROTOCOL)
    missing_protocol_funnel_terms = missing_markers(
        protocol, DIRECTION_FUNNEL_TERMS
    )
    if missing_protocol_funnel_terms:
        raise ValidationError(
            "题库与题解生产协议缺少方向收窄契约："
            + "、".join(missing_protocol_funnel_terms)
        )

    reading_guide = read_text(READING_GUIDE)
    for marker in (
        "## 先做交接验收六项，再做自然可达七项",
        "交接六项",
        "自然可达七项",
        "最小条件替换",
    ):
        if marker not in reading_guide:
            raise ValidationError(
                f"人类读题与算法确认没有区分两层的验收口径：{marker}"
            )

    for path in (PROTOCOL, TEMPLATE, REPO_SKILL, AGENTS):
        text = read_text(path)
        label = str(display_path(path))
        missing_terms = missing_markers(
            text, NATURAL_REACHABILITY_SHARED_TERMS
        )
        if missing_terms:
            raise ValidationError(
                f"{label} 的自然可达标准未同步："
                + "、".join(missing_terms)
            )

    t0_readme = read_text(T0_README)
    stale_entry = "数据范围提供了什么性能信号"
    if stale_entry in t0_readme:
        raise ValidationError(
            "T0 总规范仍把数据范围放进第一切入点："
            + stale_entry
        )
    required_t0_order = [
        "数据范围不得在慢过程和第一次变化之前读取",
        "### 5.4.1 现场硬顺序：标题职责不能替代读题顺序",
        "-> 第一次变化和答案确定时刻",
        "-> 数据范围、最坏预算和待验证方向",
        "旧文多数仍在“第一切入点”提前读范围，因此当前只能算事后拆解",
    ]
    missing_t0_order = missing_markers(t0_readme, required_t0_order)
    if missing_t0_order:
        raise ValidationError(
            "T0 总规范没有锁定新现场顺序："
            + "、".join(missing_t0_order)
        )

    migration = read_text(T0_MIGRATION)
    required_migration = [
        "现场推导",
        "事后重建",
        "事后校验",
        "旧 T0 长文默认属于“事后拆解”",
        "已按新现场顺序完成迁移 | 0 篇",
        "缺少任一项，只能写“事后拆解”或“待迁移”",
    ]
    missing_migration = missing_markers(migration, required_migration)
    if missing_migration:
        raise ValidationError(
            "T0 旧文迁移边界缺少判定条件："
            + "、".join(missing_migration)
        )

    demo = read_text(DEMO)
    validate_demo_acceptance_contract(demo, "小白读题现场示范")

    for path in SHARED_CONTRACT_DOCUMENTS:
        text = read_text(path)
        label = str(display_path(path))
        validate_live_generation_cards(text, label)
        validate_nine_field_contract(text, label)
        validate_expanded_statement_contract(text, label)
        for stale in STALE_CONTRACT_PHRASES:
            if stale in text:
                raise ValidationError(f"{label} 仍残留旧标准：{stale}")

    for path in STRUCTURED_CONTRACT_DOCUMENTS:
        text = read_text(path)
        label = str(display_path(path))
        validate_object_table_contract(text, label)
        validate_first_change_contract(text, label)
        validate_candidate_contract(text, label)

    agents = read_text(AGENTS)
    required_agents_questions = [
        "问题 4：照着最笨的办法走一遍，第一步先处理谁",
        "问题 5：走完以后，哪一刻什么变了",
        "问题 6：这个笨办法最坏会重复多少",
        "问题 7：带着这个代价重看",
        "问题 8：这些操作需要什么方向来承担",
        "问题 9：方向已经定了，状态、更新顺序、不变量、代码和反例",
        "知道可能太贵 -> 不知道留下什么、何时丢掉 -> 交接 7",
    ]
    for marker in required_agents_questions:
        if marker not in agents:
            raise ValidationError(f"AGENTS.md 的九问或现场因果已过期：{marker}")

    stale_agents_questions = [
        "问题 4：照着最笨的办法走一遍，哪一刻什么变了",
        "问题 5：这个笨办法最坏会重复多少",
        "问题 6：带着这个代价重看",
        "问题 7：这些操作需要什么方向来承担",
        "问题 8：方向已经定了",
    ]
    for stale in stale_agents_questions:
        if stale in agents:
            raise ValidationError(f"AGENTS.md 仍残留旧九问编号：{stale}")

    readme = read_text(ALGORITHM_README)
    stale_readme = ("第一层六个方向判断阶段", "方向确认后的 8 个推导确认点")
    for stale in stale_readme:
        if stale in readme:
            raise ValidationError(f"算法学习 README 仍残留旧复习页说明：{stale}")
    if "七阶段、九次交接" not in readme:
        raise ValidationError("算法学习 README 没有说明七阶段、九次交接")


def fixture_chain(order: list[int]) -> list[Handoff]:
    handoffs: list[Handoff] = []
    path = Path("fixture.md")
    for sequence, index in enumerate(order, start=1):
        lines = [f"## 交接 {index}", "```text"]
        for field in HANDOFF_FIELDS:
            lines.append(f"{field}：______")
        if index == 2:
            for field in EXPANDED_STATEMENT_FIELDS:
                suffix = "事实 / 推论 / 推测" if field == "来源：" else "______"
                lines.append(f"{field}{suffix}")
            lines.append(f"{EXPANDED_STATEMENT_COMPOSED_FIELD}______")
            lines.append("")
            lines.append(EXPANDED_STATEMENT_FIRST_CHANGE)
            lines.append(EXPANDED_STATEMENT_SECOND_CHANGE)
        lines.append("```")
        if index == 6:
            lines.extend(["", "官方约束 n <= 10^5；最坏操作预算约为 n log n。"])
        handoffs.append(
            Handoff(path=path, index=index, line=sequence, block="\n".join(lines))
        )
    return handoffs


def replace_diagnostic_value(
    handoff: Handoff,
    field: str,
    value: str,
) -> Handoff:
    block, count = re.subn(
        rf"(?m)^{re.escape(field)}：.*$",
        f"{field}：{value}",
        handoff.block,
        count=1,
    )
    if count != 1:
        raise ValidationError(
            f"{handoff.location} 测试夹具找不到字段：{field}"
        )
    return Handoff(
        path=handoff.path,
        index=handoff.index,
        line=handoff.line,
        block=block,
    )


def append_to_handoff(handoff: Handoff, text: str) -> Handoff:
    return Handoff(
        path=handoff.path,
        index=handoff.index,
        line=handoff.line,
        block=f"{handoff.block}\n{text}",
    )


def derivation_gate_fixture() -> list[Handoff]:
    chain = fixture_chain(list(range(1, 10)))
    chain[3] = append_to_handoff(
        chain[3],
        "逐行手算最小完整例子：按顺序检查每个对象，记录看到谁、做了什么，"
        "直到得到题目要求的输出。",
    )
    chain[4] = replace_diagnostic_value(
        chain[4],
        "做完后新增了什么证据",
        "第一次变化：第一次满足条件时，答案位置从此确定。",
    )
    chain[6] = append_to_handoff(
        chain[6],
        "回到交接 4 的同一条过程，带着最坏预算重看最小例子：同一个值被"
        "重复查询；更早的记录一旦失效，需要加入、读取并删除。",
    )
    chain[6] = replace_diagnostic_value(
        chain[6],
        "做完后新增了什么证据",
        "第二次变化：同一份历史信息被重复读取，旧记录在条件改变后失效。",
    )
    chain[7] = append_to_handoff(
        chain[7],
        "候选甲支持加入和读取，缺口是不能保序，并且在旧记录失效时无法删除；"
        "候选乙支持这些操作，缺口是维护顺序更复杂，时间代价仍在预算内。"
        "比较后确认候选乙方向。",
    )
    return chain


def expect_failure(label: str, action) -> None:
    try:
        action()
    except ValidationError:
        return
    raise ValidationError(f"负向夹具没有检出预期错误：{label}")


def run_fixture_checks() -> None:
    ordered = fixture_chain(list(range(1, 10)))

    live_values = [
        "事后重建",
        LIVE_FIRST_PREVIOUS_EVIDENCE,
        "能确认输入、输出和题目保证",
        "还不能把静态事实变成人的动作",
        "一个人拿到输入后先做什么",
        "圈出输入和返回要求",
        "得到一份能指回原句的事实表",
        "仍不能说明对象身份和有效期",
        "交接 1 的原句核对",
    ]
    valid_live_card = "\n".join(
        f"{field}{value}"
        for field, value in zip(LIVE_GENERATION_FIELDS, live_values)
    )
    validate_live_generation_card(valid_live_card, "正向现场九字段")
    expect_failure(
        "现场九字段缺少上一份证据",
        lambda: validate_live_generation_card(
            valid_live_card.replace(
                f"上一份证据：{LIVE_FIRST_PREVIOUS_EVIDENCE}\n", ""
            ),
            "缺上一份证据夹具",
        ),
    )
    expect_failure(
        "事后重建冒充真正的原话疑问",
        lambda: validate_live_generation_card(
            valid_live_card.replace(
                "本步由上一份证据逼出的疑问：一个人拿到输入后先做什么",
                "真正的原话疑问：一个人拿到输入后先做什么",
            ),
            "冒充现场夹具",
        ),
    )
    expect_failure(
        "现场卡缺少现场类型",
        lambda: validate_live_generation_card(
            valid_live_card.replace("现场类型：事后重建\n", ""),
            "缺现场类型夹具",
        ),
    )
    expect_failure(
        "现场类型不合法",
        lambda: validate_live_generation_card(
            valid_live_card.replace("现场类型：事后重建", "现场类型：回忆"),
            "非法现场类型夹具",
        ),
    )

    validate_nine_field_contract(
        "\n".join(f"{field}：" for field in HANDOFF_FIELDS),
        "正向九字段",
    )
    expect_failure(
        "九字段名称被截短",
        lambda: validate_nine_field_contract(
            "\n".join(
                f"{field}：" for field in HANDOFF_FIELDS
            ).replace("它还不能说明什么：", "它还不能说明："),
            "错名夹具",
        ),
    )

    validate_object_table_contract(
        "| " + " | ".join(OBJECT_TABLE_FIELDS) + " |",
        "正向七列对象表",
    )
    expect_failure(
        "对象表退回六列",
        lambda: validate_object_table_contract(
            "| " + " | ".join(OBJECT_TABLE_FIELDS[:-1]) + " |",
            "六列夹具",
        ),
    )

    validate_first_change_contract(
        "\n".join(FIRST_CHANGE_FIELDS),
        "正向第一次变化六项",
    )
    expect_failure(
        "第一次变化缺少时间边界",
        lambda: validate_first_change_contract(
            "\n".join(FIRST_CHANGE_FIELDS[:-1]),
            "缺第六项夹具",
        ),
    )

    expanded_statement = "\n".join(
        [
            "原句（不改写）：从当前位置向右找第一个严格更大的值。",
            "代词指向：“当前位置”指当前下标 i。",
            "谁在做事、手里有什么：我拿着 nums[i] 和它右侧的序列。",
            "第一步：从 i + 1 开始检查。",
            "重复动作：逐项比较是否严格大于 nums[i]。",
            "动作改变或停止：第一次满足时停止；越界也停止。",
            "最后交回：交回距离，不是值。",
            "忽略会错在：忽略“严格”会把相等误判为满足。",
            "来源：事实",
            EXPANDED_STATEMENT_COMPOSED_FIELD + "从 i + 1 向右检查，第一次严格更大时交回距离。",
            EXPANDED_STATEMENT_FIRST_CHANGE,
            EXPANDED_STATEMENT_SECOND_CHANGE,
        ]
    )
    validate_expanded_statement_contract(
        expanded_statement, "正向阶段 2 扩写"
    )
    expect_failure(
        "阶段 2 扩写缺少代词指向",
        lambda: validate_expanded_statement_contract(
            expanded_statement.replace("代词指向：“当前位置”指当前下标 i。\n", ""),
            "缺代词夹具",
        ),
    )
    expect_failure(
        "阶段 2 扩写缺少合成过程",
        lambda: validate_expanded_statement_contract(
            expanded_statement.replace(
                EXPANDED_STATEMENT_COMPOSED_FIELD + "从 i + 1 向右检查，第一次严格更大时交回距离。\n",
                "",
            ),
            "缺合成夹具",
        ),
    )
    expect_failure(
        "阶段 2 两次变化位置颠倒",
        lambda: validate_expanded_statement_contract(
            expanded_statement.replace(
                EXPANDED_STATEMENT_FIRST_CHANGE,
                "__FIRST_PLACEHOLDER__",
            )
            .replace(
                EXPANDED_STATEMENT_SECOND_CHANGE,
                EXPANDED_STATEMENT_FIRST_CHANGE,
            )
            .replace("__FIRST_PLACEHOLDER__", EXPANDED_STATEMENT_SECOND_CHANGE),
            "变化错位夹具",
        ),
    )

    validate_beginner_causal_table(
        "## 小白现场原话：每一步为什么自然产生\n\n"
        "| "
        + " | ".join(BEGINNER_CAUSAL_COLUMNS)
        + " |\n",
        "正向六列小白现场表",
    )
    expect_failure(
        "小白现场表缺少仍不能做什么",
        lambda: validate_beginner_causal_table(
            "## 小白现场原话：每一步为什么自然产生\n\n"
            "| "
            + " | ".join(BEGINNER_CAUSAL_COLUMNS[:-1])
            + " |\n",
            "缺第六列夹具",
        ),
    )

    validate_candidate_contract(
        "\n".join(CANDIDATE_ZONE_FIELDS),
        "正向待验证方向六项",
    )
    expect_failure(
        "待验证方向缺少不能选择的理由",
        lambda: validate_candidate_contract(
            "\n".join(CANDIDATE_ZONE_FIELDS[:-1]),
            "缺候选证据夹具",
        ),
    )

    live_call = (
        "HANDOFFS.map((handoff) => renderLiveHandoffCard(handoff)).join(\"\")"
    )
    complete_call = (
        "HANDOFFS.map((handoff) => renderCompleteHandoffCard(handoff, "
        "{ compact: true, idPrefix: \"handoff-complete\" })).join(\"\")"
    )
    valid_site = (
        f"{live_call}\n<details class=\"review-diagnostics\">"
        f"{complete_call}</details>"
    )
    validate_site_handoff_placement(valid_site)

    retrospective_in_live = (
        f"<details class=\"review-diagnostics\">{complete_call}</details>"
        f"\n{complete_call}"
    )
    expect_failure(
        "九字段完整卡又被放回现场区",
        lambda: validate_site_handoff_placement(retrospective_in_live),
    )

    stage_three_site = """
const state = { bankHandoff: 3, };
function normalizeBankHandoff(value) {
  return [3, 4, 5].includes(value) ? value : 3;
}
async function renderFactBank(query = new URLSearchParams()) {
  state.bankStage = normalizeBankStage(query.get("stage"));
  state.bankHandoff = state.bankStage === 3 ? normalizeBankHandoff(query.get("handoff")) : 3;
}
function bankHref({ stage = 1, handoff = state.bankHandoff } = {}) {
  const normalizedStage = normalizeBankStage(stage);
  if (normalizedStage === 3) {
    params.set("handoff", String(normalizeBankHandoff(handoff)));
  }
}
function renderBankStageThree(record) {
  const handoff = normalizeBankHandoff(state.bankHandoff);
  return `
    <nav class="bank-stage-subnavigation">${HANDOFFS.slice(2, 5)}</nav>
    ${renderLiveHandoffCard(HANDOFFS[handoff - 1], { compact: true })}
    ${handoff === 4 && record.officialExamples?.length ? "examples" : ""}
  `;
}
function renderBankStageGate(record, stage) {
  const handoff = stage === 3 ? normalizeBankHandoff(state.bankHandoff) : null;
  const previous = handoff ? (handoff === 3 ? { stage: 2 } : { stage: 3, handoff: handoff - 1 }) : null;
  const next = handoff ? (handoff === 5 ? { stage: 4, handoff: null } : { stage: 3, handoff: handoff + 1 }) : null;
}
"""
    validate_bank_stage_three_handoff(stage_three_site)
    expect_failure(
        "阶段 3 同时渲染三张现场卡",
        lambda: validate_bank_stage_three_handoff(
            stage_three_site.replace(
                "${renderLiveHandoffCard(HANDOFFS[handoff - 1], { compact: true })}",
                "${renderLiveHandoffCard(HANDOFFS[2], { compact: true })}"
                "${renderLiveHandoffCard(HANDOFFS[3], { compact: true })}"
                "${renderLiveHandoffCard(HANDOFFS[4], { compact: true })}",
            )
        ),
    )
    expect_failure(
        "阶段 3 缺少交接子入口",
        lambda: validate_bank_stage_three_handoff(
            stage_three_site.replace("HANDOFFS.slice(2, 5)", "HANDOFFS")
        ),
    )
    expect_failure(
        "阶段 3 提前渲染后续交接卡",
        lambda: validate_bank_stage_three_handoff(
            stage_three_site.replace(
                "${renderLiveHandoffCard(HANDOFFS[handoff - 1], { compact: true })}",
                "${renderLiveHandoffCard(HANDOFFS[5], { compact: true })}",
            )
        ),
    )

    reversed_middle = fixture_chain([1, 2, 3, 4, 5, 7, 6, 8, 9])
    expect_failure(
        "交接 7 排在交接 6 前",
        lambda: validate_handoff_sequence(reversed_middle),
    )

    missing_field = fixture_chain(list(range(1, 10)))
    broken_block = missing_field[2].block.replace(
        "如果答不出，退回哪里：______\n", ""
    )
    missing_field[2] = Handoff(
        path=missing_field[2].path,
        index=3,
        line=missing_field[2].line,
        block=broken_block,
    )
    expect_failure(
        "交接缺九字段之一",
        lambda: validate_handoff_fields(missing_field[2]),
    )

    legal_candidate = fixture_chain(list(range(1, 10)))
    legal_candidate[5] = Handoff(
        path=legal_candidate[5].path,
        index=6,
        line=legal_candidate[5].line,
        block=legal_candidate[5].block
        + "\n### 范围后的待验证方向（未获证明资格）\n"
        + "\n".join(CANDIDATE_ZONE_FIELDS),
    )
    validate_data_range_zone(legal_candidate[5])

    concrete_outside_zone = fixture_chain(list(range(1, 10)))
    concrete_outside_zone[5] = Handoff(
        path=concrete_outside_zone[5].path,
        index=6,
        line=concrete_outside_zone[5].line,
        block=concrete_outside_zone[5].block + "\n这里应该使用 HashMap。",
    )
    expect_failure(
        "交接 6 的候选写在待验证区外",
        lambda: validate_data_range_zone(concrete_outside_zone[5]),
    )

    missing_candidate_field = fixture_chain(list(range(1, 10)))
    missing_candidate_field[5] = Handoff(
        path=missing_candidate_field[5].path,
        index=6,
        line=missing_candidate_field[5].line,
        block=missing_candidate_field[5].block
        + "\n### 范围后的待验证方向（未获证明资格）\n"
        + "\n".join(CANDIDATE_ZONE_FIELDS[:-1]),
    )
    expect_failure(
        "待验证方向缺少六字段之一",
        lambda: validate_data_range_zone(missing_candidate_field[5]),
    )

    early_leak = fixture_chain(list(range(1, 10)))
    early_leak[2] = Handoff(
        path=early_leak[2].path,
        index=3,
        line=early_leak[2].line,
        block=early_leak[2].block + "\n下一步使用栈。",
    )
    expect_failure(
        "交接 3 提前泄漏具体候选",
        lambda: validate_candidate_gate(early_leak),
    )

    handoff_seven_leak = fixture_chain(list(range(1, 10)))
    handoff_seven_leak[6] = Handoff(
        path=handoff_seven_leak[6].path,
        index=7,
        line=handoff_seven_leak[6].line,
        block=handoff_seven_leak[6].block + "\n这里使用单调栈。",
    )
    expect_failure(
        "交接 7 提前泄漏候选",
        lambda: validate_candidate_gate(handoff_seven_leak),
    )

    early_selection = fixture_chain(list(range(1, 10)))
    early_selection[4] = Handoff(
        path=early_selection[4].path,
        index=5,
        line=early_selection[4].line,
        block=early_selection[4].block + "\n所以选择这个方向。",
    )
    expect_failure(
        "交接 1 至 6 提前出现选择语气",
        lambda: validate_candidate_gate(early_selection),
    )

    derivation_positive = derivation_gate_fixture()
    validate_derivation_gates(derivation_positive)
    validate_candidate_gate(derivation_positive)

    slow_process_with_range = derivation_gate_fixture()
    slow_process_with_range[3] = append_to_handoff(
        slow_process_with_range[3],
        "数据范围：n <= 10^5。",
    )
    expect_failure(
        "交接 4 提前写入数据范围",
        lambda: validate_slow_process_gate(slow_process_with_range[3]),
    )

    slow_process_with_compact_range = derivation_gate_fixture()
    slow_process_with_compact_range[3] = append_to_handoff(
        slow_process_with_compact_range[3],
        "这里共有 n=100000 个对象。",
    )
    expect_failure(
        "交接 4 用紧凑写法提前写入范围",
        lambda: validate_slow_process_gate(
            slow_process_with_compact_range[3]
        ),
    )

    slow_process_with_chinese_budget = derivation_gate_fixture()
    slow_process_with_chinese_budget[3] = append_to_handoff(
        slow_process_with_chinese_budget[3],
        "整个过程大约五十亿次。",
    )
    expect_failure(
        "交接 4 用中文数量提前写入预算",
        lambda: validate_slow_process_gate(
            slow_process_with_chinese_budget[3]
        ),
    )

    slow_process_with_current_maximum = derivation_gate_fixture()
    slow_process_with_current_maximum[3] = append_to_handoff(
        slow_process_with_current_maximum[3],
        "当前最大值已经分开，但还没有一次比较能说明最终答案。"
        "最多能说明这里需要继续比较。",
    )
    validate_slow_process_gate(slow_process_with_current_maximum[3])

    slow_process_with_explicit_upper_bound = derivation_gate_fixture()
    slow_process_with_explicit_upper_bound[3] = append_to_handoff(
        slow_process_with_explicit_upper_bound[3],
        "上限 100000。",
    )
    expect_failure(
        "交接 4 用上限提前写入范围",
        lambda: validate_slow_process_gate(
            slow_process_with_explicit_upper_bound[3]
        ),
    )

    copied_first_change = derivation_gate_fixture()
    copied_first_change[6] = replace_diagnostic_value(
        copied_first_change[6],
        "做完后新增了什么证据",
        diagnostic_values(copied_first_change[4])["做完后新增了什么证据"],
    )
    expect_failure(
        "交接 7 逐字复制交接 5 的证据",
        lambda: validate_second_change_gate(copied_first_change),
    )

    prefixed_first_change = derivation_gate_fixture()
    prefixed_first_change[6] = replace_diagnostic_value(
        prefixed_first_change[6],
        "做完后新增了什么证据",
        "第二次变化："
        + diagnostic_values(prefixed_first_change[4])[
            "做完后新增了什么证据"
        ],
    )
    expect_failure(
        "交接 7 仅在交接 5 原文前加第二次变化",
        lambda: validate_second_change_gate(prefixed_first_change),
    )

    shortcut_optimization = fixture_chain(list(range(1, 10)))
    shortcut_optimization[6] = append_to_handoff(
        shortcut_optimization[6],
        "回到交接 4 的同一条过程，预算显示暴力太慢，所以优化。",
    )
    expect_failure(
        "交接 7 只写暴力太慢所以优化",
        lambda: validate_second_change_gate(shortcut_optimization),
    )

    direction_without_comparison = derivation_gate_fixture()
    direction_without_comparison[7] = append_to_handoff(
        fixture_chain(list(range(1, 10)))[7],
        "候选甲已经确定，方向就是它。",
    )
    expect_failure(
        "交接 8 没有支持缺口失效和代价就比较方向",
        lambda: validate_direction_confirmation_gate(
            direction_without_comparison
        ),
    )

    duplicate_questions = (
        "const BEGINNER_QUESTION_CARD = [\n"
        + '  {\n    stage: "对象",\n  },\n'
        + '  {\n    stage: "最笨过程",\n  },\n'
        + '  {\n    stage: "第一次变化",\n  },\n'
        + '  {\n    stage: "数据范围",\n  },\n'
        + '  {\n    stage: "重复",\n  },\n'
        + '  {\n    stage: "多余",\n  },\n'
        + '  {\n    stage: "多余",\n  },\n'
        + '  {\n    stage: "多余",\n  },\n'
        + '  {\n    stage: "多余",\n  },\n'
        + '  {\n    stage: "多余",\n  },\n'
        + "];\n"
    )
    expect_failure(
        "九问卡重复成十项",
        lambda: validate_beginner_question_structure(
            duplicate_questions, "九问卡"
        ),
    )

    validate_beginner_question_structure(
        "const BEGINNER_ACTION_STEPS = [\n"
        + '  {\n    action: "对象",\n  },\n'
        + '  {\n    action: "最笨",\n  },\n'
        + '  {\n    action: "第一次变化",\n  },\n'
        + '  {\n    action: "数据范围",\n  },\n'
        + '  {\n    action: "带着预算重复",\n  },\n'
        + '  {\n    action: "候选",\n  },\n'
        + '  {\n    action: "方向",\n  },\n'
        + '  {\n    action: "状态",\n  },\n'
        + '  {\n    action: "反例",\n  },\n'
        + "];\n",
        "正向起步动作表",
    )

    if extract_handoffs("```md\n## 交接 1\n```\n", Path("fenced.md")):
        raise ValidationError("负向夹具没有忽略代码块里的示例标题")

    validate_handoff_sequence(ordered)


def main() -> int:
    try:
        run_fixture_checks()
        total_chains = 0
        for path in CHECKED_DOCUMENTS:
            total_chains += validate_document(path)
        validate_site_app(SITE_APP)
        validate_maintained_guides()
    except ValidationError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    print(
        "OK: 九次交接、阶段 2 扩写、九字段、待验证方向六字段、九问结构"
        "、慢过程越级门控、第二次变化门控、方向确认门控和页面验收均已通过"
        f"（{total_chains} 条完整现场链）"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
