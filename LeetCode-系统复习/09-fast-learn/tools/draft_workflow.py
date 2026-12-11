#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为 05 总题单的每一题生成「快速理解 + 快速记忆」题解草稿（JSON），写入 data/drafts/<slug>.json。"""

import json
import os

BASE = '/Users/a123456/Desktop/Obsidian/学习文库/LeetCode-系统复习/09-fast-learn'
DATA = os.path.join(BASE, 'data')
DRAFTS = os.path.join(DATA, 'drafts')
os.makedirs(DRAFTS, exist_ok=True)

problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))
refs = json.load(open(os.path.join(DATA, 'ref.json'), encoding='utf-8'))

TODO = [p for p in problems if not os.path.exists(os.path.join(DRAFTS, p['slug'] + '.json'))]
ONLY = args.get('only')
if ONLY:
    only_set = set(ONLY)
    TODO = [p for p in problems if p['slug'] in only_set]
LIMIT = args.get('limit')
if LIMIT:
    TODO = TODO[:int(LIMIT)]
BATCH = int(args.get('batch', 13))

RULES = """\
# 最高原则（压倒一切）

这份文档的唯一目的：让读者**快速理解**、**快速记住**、考场能**闭卷默写出来**。
任何写法如果增加了阅读负担却没有增加记忆价值，一律删掉。
不要写成论文，不要炫技，不要为了显得专业而堆术语。

# 五条硬性要求

1. **一题一文档**（你只负责一题，输出 JSON 字段，由脚本装配）。
2. **必须含题干**：脚本已从官方题面注入，你不需要重复写。但要读它，确保你的分析贴合题意。
3. **必须含答案**：Java 代码，放 `java` 字段。
4. **答案写法**（最重要）：
   - 目标是让人一眼看懂、能背下来。**平铺展开，拒绝压缩**。
   - 禁止：三元表达式嵌套、`a[i++] = x` 这类复合动作、一行写多个语句、
     链式调用套娃（`map.computeIfAbsent(...).add(...)`）、lambda 写核心逻辑、
     单字母变量名（循环下标 i/j/k 除外）、位运算技巧堆叠。
   - 变量名要能读出含义：`left`、`windowSum`、`maxLength`、`charCount`。
   - 每个关键步骤上方一行中文注释，说明「这一步在做什么、为什么现在做」，不要翻译语法。
   - 先给**时间复杂度最优且能写平铺**的解法作为主解法；若还有更简单但略慢、更易背的写法，
     放 `variants` 里一句话提及即可，不要把两套代码都塞进 `java`。
   - 代码必须能在 **JDK 8** 下 `javac` 通过：
     · 类名 `Solution`，方法签名与官方一致；
     · 禁用 `var`、`List.of`、`Map.of`、`String.repeat`、switch 表达式、文本块；
     · 用到的类必须 import（java.util.* 里的按需 import）。
   - `java` 字段里**只放代码**，不要 markdown 围栏。
5. **`range`（数据量与算法分析）要足够完整**：
   - 把约束翻译成「能承受什么复杂度」：例如 n ≤ 10^5 → O(n^2) 不可行，O(n log n) 安全；
   - 明确写出主解法的时间/空间复杂度，并指出是**哪一段循环/递归**贡献的。

# 记忆工程（决定这篇有没有价值）

- `hook`：一句**口诀**，≤ 20 字，能让人想起整套做法。例：「右扩左跳，长度随时记」。
- `idea`：1-2 句话说清「这题在干什么」，不要复述题目，要直接说破题点。
- `mainSolution`：主解法**名称**，≤ 20 字，只写方法名（例：「单调栈存下标」「二维 DP + 一维滚动」），
  不要写解释、不要写句子。
- `signals`：3 条「看到什么特征就用它」，要具体可判断，不要写「一般用贪心」这种空话。
- `trace`：把代码**按执行顺序**用大白话念一遍，4-8 步，每步一个动作。
- `evolution`：从最笨的做法推到最优，必须写清「哪一步消除了哪份重复工作」。
  这是理解的核心，要有数字（比如「n=5 万时 2.5×10^9 次操作，会超时」）。
- `decisions`：3-5 条关键决策（选了什么、为什么不选另一个）。
- `complexity`：2-3 行对比（暴力 / 次优 / 主解法）。
- `pitfalls`：3-4 条真实易错点，必须给「错误写法 vs 正确写法」对照 + 为什么会错。
- `selfTest`：3-5 个**闭卷自测问题**，要能验出「是否真懂了」，不要问「这题用什么方法」。
- `variants`：这题能换皮成什么题、识别信号是什么；没有就写「本题暂无常见变形」。

# 输出

只输出 JSON（通过 finish 工具），字段见 schema。所有文字用简体中文。
`java` 必须是完整可编译的类，不要省略任何 import 或辅助方法。
"""

SCHEMA = {
    "type": "object",
    "properties": {
        "hook": {"type": "string"},
        "idea": {"type": "string"},
        "signals": {"type": "array", "items": {"type": "string"}},
        "mainSolution": {"type": "string"},
        "timeComplexity": {"type": "string"},
        "spaceComplexity": {"type": "string"},
        "java": {"type": "string"},
        "trace": {"type": "array", "items": {"type": "string"}},
        "range": {"type": "string"},
        "evolution": {"type": "string"},
        "decisions": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
        "complexity": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
        "pitfalls": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
        "selfTest": {"type": "array", "items": {"type": "string"}},
        "variants": {"type": "string"},
    },
    "required": ["hook", "idea", "signals", "mainSolution", "timeComplexity", "spaceComplexity",
                 "java", "trace", "range", "evolution", "decisions", "complexity", "pitfalls",
                 "selfTest", "variants"],
    "additionalProperties": False,
}


def prompt_for(p):
    ex = []
    for i, item in enumerate(p.get('ex') or [], 1):
        if isinstance(item, list) and len(item) == 2:
            ex.append('示例%d: 输入 %s -> 输出 %s' % (i, item[0], item[1]))
        elif isinstance(item, dict):
            ex.append('示例%d: %s' % (i, json.dumps(item, ensure_ascii=False)))
    cons = '\n'.join('- ' + c for c in (p.get('cons') or []))

    ref = refs.get(p['slug'])
    ref_block = ''
    if ref:
        ref_block = (
            '\n# 参考实现（已通过验证，可作为正确性锚）\n'
            '下面的代码逻辑是**正确**的，但写法偏紧凑，不符合「平铺易读」要求。\n'
            '请把它改写成更平铺、加了中文注释、变量名更清晰的版本；**语义不能变**，\n'
            '也不要为了「更优」而改变算法（除非它明显不是最优解）。\n'
            '```java\n' + ref['code'] + '\n```\n'
            + ('\n原有测试用例（用于自查）：\n' + '\n'.join(
                '- %s 期望 %s' % (t.get('expr', ''), t.get('want', '')) for t in ref.get('tests', []))
               if ref.get('tests') else '')
        )
    else:
        ref_block = ('\n# 参考实现\n本题没有现成参考代码，请自行写出正确且平铺的 Java 解法。'
                     '写完后在脑中用示例数据走一遍，确保边界（空输入、单元素、全相同）不崩。\n')

    return RULES + f"""
# 本题

- 序号（优先级）：{p['order']} / 78
- 题号：{p['num']}
- 中文名：{p['cn']}
- 英文名：{p.get('en') or ''}
- 难度：{p['diff']}
- 力扣链接：{p['url']}
- 官方 Java 签名（必须严格沿用，不要改方法名/参数类型）：
```
{(p.get('java') or '').strip()}
```

# 官方题干

{p['stmt'].strip()}

# 官方示例

{chr(10).join(ex) if ex else '（以题面为准）'}

# 数据范围（官方）

{cons if cons else '（以题面为准）'}
{ref_block}
现在按 schema 输出 JSON。注意 `java` 字段必须是完整可编译的类。
"""


def chunk(seq, n):
    return [seq[i:i + n] for i in range(0, len(seq), n)]


phase("draft")
log("problems to draft: %d" % len(TODO))


async def one(p):
    """跑一个 agent 并**立刻落盘**，避免单个 agent 卡住拖累整批。"""
    out = os.path.join(DRAFTS, p['slug'] + '.json')
    if os.path.exists(out):
        return 'skip:' + p['slug']
    try:
        r = await agent(prompt_for(p), schema=SCHEMA, role="题解 %s %s" % (p['num'], p['cn']))
    except Exception as e:
        log('FAIL %s: %s' % (p['slug'], e))
        return 'fail:' + p['slug']
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    return 'ok:' + p['slug']


total = 0
for bi, batch in enumerate(chunk(TODO, BATCH), 1):
    log("batch %d: %d problems" % (bi, len(batch)))
    got = await parallel(batch, lambda p: one(p))
    total += sum(1 for g in got if str(g).startswith('ok:'))
    log("batch %d done, ok=%d" % (bi, total))

print("drafted %d problems" % total)