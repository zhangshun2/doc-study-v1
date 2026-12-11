#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 agent 草稿（data/drafts/<slug>.json）与官方题面合成「一题一文档」：
   题解/<order>-<num>-<中文名>.md

文档结构（固定五段，位置即记忆线索）：
   速览 / 题干 / 答案 / 数据量与算法分析 / 记忆与自测

用法：
  python3 tools/render_docs.py              # 渲染全部已就绪草稿
  python3 tools/render_docs.py --only 3      # 只渲染某题（slug 或题号）
  python3 tools/render_docs.py --check       # 只检查缺哪些草稿
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
DRAFTS = os.path.join(DATA, 'drafts')
OUT = os.path.join(BASE, '题解')

BAD = re.compile(r'[/\\:*?"<>|\n]')
NEEDED = ('hook', 'idea', 'signals', 'mainSolution', 'timeComplexity', 'spaceComplexity',
          'java', 'trace', 'range', 'evolution')


def safe(s):
    return BAD.sub('-', str(s)).strip()


def doc_name(p):
    return '%02d-%s-%s.md' % (p['order'], safe(p['num']), safe(p['cn']))


def fmt_examples(p):
    out = []
    for i, item in enumerate(p.get('ex') or [], 1):
        if not item:
            continue
        out += ['**示例 %d**' % i, '', '```text']
        if isinstance(item, dict):
            for key in ('输入', '输出', '解释'):
                if item.get(key):
                    out.append('%s：%s' % (key, item[key]))
        elif len(item) == 2 and not re.match(r'^\s*(输入|Input)', str(item[0])):
            out += ['输入：%s' % item[0], '输出：%s' % item[1]]
        else:
            out += [str(x).rstrip() for x in item]
        out += ['```', '']
    return '\n'.join(out).rstrip()


def fmt_cons(p):
    cons = [c for c in (p.get('cons') or []) if c]
    if not cons:
        return '（以官方题面为准）'
    return '\n'.join('- `%s`' % c.strip('`') for c in cons)


def table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |',
             '|' + '|'.join(['---'] * len(headers)) + '|']
    for r in rows:
        cells = [str(x).replace('\n', ' ') for x in r]
        while len(cells) < len(headers):
            cells.append('')
        lines.append('| ' + ' | '.join(cells[:len(headers)]) + ' |')
    return '\n'.join(lines)


def short(text, limit=40):
    """速览块里只留一句话，遇到括号/分号就断，避免截断到半个括号。"""
    text = str(text).strip().replace('\n', ' ')
    if len(text) <= limit:
        return text.rstrip('。')
    for sep in ('。', '；', '，', ']', '）', ')', ','):
        cut = text.find(sep)
        if 3 < cut <= limit:
            end = cut + 1 if sep in (']', '）', ')') else cut
            return text[:end].rstrip('。；，, ')
    return text[:limit].rstrip('。；，, ') + '…'


def render(p, d, theme_css=''):
    title = '%d · %s. %s' % (p['order'], p['num'], p['cn'])
    if p.get('en'):
        title += ' / ' + p['en']

    L = ['---',
         'leetcodeId: %s' % (p['num'] if not p['num'].startswith('补充题') else '912'),
         'titleCn: "%s"' % p['cn'],
         'difficulty: "%s"' % p['diff'],
         'slug: %s' % p['slug'],
         'order: %d' % p['order'],
         '---',
         '',
         theme_css,
         '',
         '# ' + title, '',
         '> [!abstract] 30 秒速览（先背这一段）',
         '> - **记忆钩子**：%s' % short(d['hook'], 30),
         '> - 主解法：%s' % short(d['mainSolution'], 34),
         '> - 时间 **%s**　空间 **%s**' % (short(d['timeComplexity'], 40), short(d['spaceComplexity'], 40)),
         '> - 定位：%s ｜ 华为考频 %s ｜ OD 覆盖 %s' % (p['src'], p['hw'], p['od']),
         '> - 原题：<%s>' % p['url'], '',
         '> [!note] 一句话思路',
         '> ' + d['idea'].replace('\n', ' '), '',
         '> [!tip] 识别信号（看到这些特征就选它）']
    for s in d['signals']:
        L.append('> - ' + str(s).replace('\n', ' '))

    L += ['', '## 题干', '', p['stmt'].strip(), '']
    ex = fmt_examples(p)
    if ex:
        L += ['### 示例', '', ex, '']
    L += ['### 提示（数据范围）', '', fmt_cons(p), '']

    L += ['## 答案', '', '```java', d['java'].strip(), '```', '']
    if d.get('trace'):
        L += ['### 代码执行流程（按顺序念一遍）', '']
        for i, s in enumerate(d['trace'], 1):
            L.append('%d. %s' % (i, s))
        L.append('')

    L += ['## 数据量与算法分析', '',
          '### 1. 数据范围决定了什么', '', d['range'].strip(), '',
          '### 2. 算法是怎么被逼出来的', '', d['evolution'].strip(), '']
    if d.get('decisions'):
        L += ['### 3. 关键决策点', '',
              table(['决策点', '选择', '理由'], d['decisions']), '']
    if d.get('complexity'):
        L += ['### 4. 复杂度对比', '',
              table(['解法', '时间', '空间', '说明'], d['complexity']), '']
    if d.get('pitfalls'):
        L += ['### 5. 易错点', '',
              table(['容易写错', '正确写法', '为什么会错'], d['pitfalls']), '']

    L += ['## 记忆与自测', '']
    if d.get('selfTest'):
        L += ['### 闭卷自测（遮住上文，逐条答）', '']
        for i, q in enumerate(d['selfTest'], 1):
            L.append('%d. %s' % (i, q))
        L.append('')
    if d.get('variants'):
        L += ['### 变形与迁移', '', d['variants'].strip(), '']

    L += ['---', '',
          '> [!info] 关联',
          '> - 总题单：[[05-总题单]]',
          '> - 来源层：%s' % p['src'], '']
    return '\n'.join(L)


def main():
    problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    theme_name = sys.argv[sys.argv.index('--theme') + 1] if '--theme' in sys.argv else 'prism'
    theme_css = '<style>\n' + themes.get(theme_name) + '\n</style>\n'
    check = '--check' in sys.argv

    done, missing = 0, []
    for p in problems:
        if only and only not in (p['slug'], p['num']):
            continue
        dp = None
        for cand in (p['slug'] + '.json', p['num'] + '.json', safe(p['slug']) + '.json'):
            path = os.path.join(DRAFTS, cand)
            if os.path.exists(path):
                dp = path
                break
        if dp is None:
            missing.append(p)
            continue
        d = json.load(open(dp, encoding='utf-8'))
        lack = [k for k in NEEDED if not d.get(k)]
        if lack:
            missing.append(p)
            if check:
                print('  INCOMPLETE', p['num'], p['cn'], 'lack', lack)
            continue
        if check:
            print('  OK', p['num'], p['cn'])
            continue
        open(os.path.join(OUT, doc_name(p)), 'w', encoding='utf-8').write(render(p, d, theme_css))
        done += 1

    if check:
        print('\nready %d / %d, missing %d' % (len(problems) - len(missing), len(problems), len(missing)))
        return
    print('rendered %d docs -> %s' % (done, OUT))
    if missing:
        print('missing draft: %d' % len(missing))
        for p in missing[:30]:
            print('   ', p['order'], p['num'], p['cn'], '->', p['slug'])


if __name__ == '__main__':
    main()