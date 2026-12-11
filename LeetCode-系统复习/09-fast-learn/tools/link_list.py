#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 data/problems.json 重建 05-总题单.md 的主表（保持列结构一致），并生成 00-题解总览.md。

「本地笔记」列用标准 markdown 链接（不用 [[a|b]]），因为竖线会破坏表格结构。

用法：
  python3 tools/link_list.py
  python3 tools/link_list.py --dry-run
"""
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
DOCS = os.path.join(BASE, '题解')
LIST = os.path.join(BASE, '05-总题单.md')
OVERVIEW = os.path.join(BASE, '00-题解总览.md')

BAD = re.compile(r'[/\\:*?"<>|\n]')
REQUIRED = ('hook', 'idea', 'signals', 'java', 'mainSolution', 'timeComplexity',
            'spaceComplexity', 'range', 'evolution')

HEADER = ('| 序 | 题号 | 题目 | 难度 | 华为考频 | 最近考频 | 小米考频 | OD 覆盖 | 来源 | 本地笔记 |',
          '|---|---|---|---|---|---|---|---|---|---|')


def safe(s):
    return BAD.sub('-', str(s)).strip()


def doc_name(p):
    return '%02d-%s-%s.md' % (p['order'], safe(p['num']), safe(p['cn']))


def short(text, limit=26):
    text = str(text).strip().replace('\n', ' ')
    if len(text) <= limit:
        return text.rstrip('。')
    for sep in ('。', '；', '，', ']', '（', '('):
        cut = text.find(sep)
        if 3 < cut <= limit:
            end = cut + 1 if sep in (']', '）', ')') else cut
            return text[:end].rstrip('。；，, ')
    return text[:limit].rstrip('。；，, ') + '…'


def md_cell(text):
    """表格单元格里不能有裸竖线。"""
    return str(text).replace('|', '\\|')


def main():
    dry = '--dry-run' in sys.argv
    problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))

    drafts = {}
    for p in problems:
        dp = os.path.join(DATA, 'drafts', p['slug'] + '.json')
        if not os.path.exists(dp):
            continue
        d = json.load(open(dp, encoding='utf-8'))
        if all(d.get(k) for k in REQUIRED):
            name = doc_name(p)
            if os.path.exists(os.path.join(DOCS, name)):
                drafts[p['slug']] = (name, d)

    print('docs ready: %d / %d' % (len(drafts), len(problems)))

    lines = open(LIST, encoding='utf-8').read().splitlines()
    start = lines.index('## 总表（78 题）')
    end = [i for i, l in enumerate(lines) if l.startswith('## 附录')][0]

    rows = []
    for p in problems:
        num_cell = '[%s](%s)' % (p['num'], p['url'])
        if p['slug'] in drafts:
            name, _ = drafts[p['slug']]
            note = '[题解](题解/%s)' % name
        else:
            note = '—'
        rows.append('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            p['order'], md_cell(num_cell), md_cell(p['cn']), p['diff'],
            p['hw'], p.get('recent') or '—', p['mi'], p['od'],
            md_cell(p['src']), md_cell(note)))

    new_lines = lines[:start] + ['## 总表（78 题）', ''] + list(HEADER) + rows + [''] + lines[end:]

    if not dry:
        open(LIST, 'w', encoding='utf-8').write('\n'.join(new_lines) + '\n')
        print('rebuilt', LIST, '| rows:', len(rows))

    ov = ['# 题解总览（快速记忆版）', '',
          '> 一题一文档，按总题单优先级排序。每篇固定五段：**速览 → 题干 → 答案 → 数据量与算法分析 → 记忆与自测**。',
          '> 复习时只看每篇顶部的「30 秒速览」回忆钩子，想不起来再往下翻。', '',
          '共 %d 篇。返回 [[05-总题单]]。' % len(drafts), '',
          '| 序 | 题目 | 难度 | 华为考频 | 主解法 | 记忆钩子 |',
          '|---|---|---|---|---|---|']
    for p in problems:
        if p['slug'] not in drafts:
            continue
        name, d = drafts[p['slug']]
        ov.append('| %d | %s | %s | %s | %s | %s |' % (
            p['order'],
            '[%s](题解/%s)' % (md_cell('%s %s' % (p['num'], p['cn'])), name),
            p['diff'], p['hw'],
            md_cell(short(d['mainSolution'], 24)),
            md_cell(short(d['hook'], 26))))

    if not dry:
        open(OVERVIEW, 'w', encoding='utf-8').write('\n'.join(ov) + '\n')
        print('wrote', OVERVIEW)


if __name__ == '__main__':
    main()