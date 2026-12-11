#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""对 compile_check 报错的题，让 agent 只重写 java 字段（保留其余分析），写回草稿。

用法（先跑 python3 tools/compile_check.py 看清失败项）：
  run_workflow(Args={"slugs": ["brick-wall", ...]})
  Args 为空时自动跑一遍 compile_check 找出所有失败项。
"""

import json
import os
import subprocess
import sys

BASE = '/Users/a123456/Desktop/Obsidian/学习文库/LeetCode-系统复习/09-fast-learn'
DATA = os.path.join(BASE, 'data')
DRAFTS = os.path.join(DATA, 'drafts')

problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))
by_slug = {p['slug']: p for p in problems}

slugs = args.get('slugs') or []
if not slugs:
    r = subprocess.run([sys.executable, os.path.join(BASE, 'tools', 'compile_check.py')],
                       capture_output=True, text=True)
    out = r.stdout or ''
    import re
    for m in re.finditer(r'^--- .*\(([^)]+)\)$', out, flags=re.M):
        slugs.append(m.group(1))
    log('auto-detected failing slugs: %s' % slugs)

if not slugs:
    print('nothing to fix')
else:
    SCHEMA = {
        "type": "object",
        "properties": {"java": {"type": "string"}},
        "required": ["java"],
        "additionalProperties": False,
    }

    def fix(slug):
        p = by_slug[slug]
        d = json.load(open(os.path.join(DRAFTS, slug + '.json'), encoding='utf-8'))
        err = ''
        try:
            from compile_check import compile_one  # noqa
        except Exception:
            pass
        prompt = f"""下面这道题的 Java 代码编译不通过（JDK 8）。请修正，只返回改正后的完整 java 字段。

# 题目
{p['num']} {p['cn']}（{p['diff']}）
链接：{p['url']}
官方签名：
{(p.get('java') or '').strip()}

# 题干
{p['stmt'].strip()}

# 约束
{chr(10).join('- ' + c for c in (p.get('cons') or []))}

# 当前不通过的代码
```java
{d.get('java', '')}
```

# 要求
- 保持同样的算法思路，只修编译错误（缺 import、类型不匹配、方法名、泛型、JDK 8 不支持的语法等）。
- 依然要平铺易读、变量名清晰、关键步骤有中文注释。
- 类名与方法签名与官方一致；只返回完整可编译的类，不要 markdown 围栏。
"""
        res = await agent(prompt, schema=SCHEMA, role="修编译 %s %s" % (p['num'], p['cn']))
        d['java'] = res['java'].strip()
        with open(os.path.join(DRAFTS, slug + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        return slug

    phase('fix')
    fixed = await parallel(slugs, lambda s: fix(s))
    print('fixed:', fixed)