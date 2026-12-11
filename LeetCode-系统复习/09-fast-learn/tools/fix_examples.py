#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重抓示例缺失题的原始题面，兼容 <pre> 与 <div class="example-block"> 两种排版。

产出 data/raw/<slug>.json，并回填 official_more.json 的 ex / cons。
用法：python3 tools/fix_examples.py
"""
import html
import json
import os
import re
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA09 = os.path.join(BASE, 'data')
RAW = os.path.join(DATA09, 'raw')
sys.path.insert(0, os.path.join(os.path.dirname(BASE), '08-题单热度', 'tools'))
from fetch_b import gql  # noqa: E402


def to_text(h):
    t = h
    t = re.sub(r'<sup>(.*?)</sup>', r'^\1', t)
    t = re.sub(r'</(p|li|pre|div|h[1-6]|tr)>', '\n', t)
    t = re.sub(r'<br\s*/?>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(t).replace('\xa0', ' ')
    t = re.sub(r'[ \t]+', ' ', t)
    return t


KEY = re.compile(r'^(输入|输出|解释|Input|Output|Explanation)\s*[:：]\s*(.*)$')


def parse_examples(h):
    """按「示例 N」切块，块内用 输入/输出/解释 三个键收集。"""
    text = to_text(h)
    lines = [l.strip() for l in text.split('\n')]

    marks = []
    for i, l in enumerate(lines):
        if re.match(r'^示例\s*\d*\s*[:：]?$', l) or re.match(r'^示例\s*\d+\s*[:：]', l) \
                or re.match(r'^Example\s*\d*\s*:?$', l):
            marks.append(i)
    marks = sorted(set(marks))
    if not marks:
        return []

    examples = []
    for idx, start in enumerate(marks):
        end = marks[idx + 1] if idx + 1 < len(marks) else len(lines)
        block = lines[start + 1:end]
        cur_key = None
        ent = {}
        for l in block:
            if re.match(r'^(提示|Constraints)\s*[:：]?', l):
                break
            m = KEY.match(l)
            if m:
                cur_key = m.group(1)
                ent[cur_key] = m.group(2).strip()
                continue
            if not l:
                continue
            if cur_key in ('解释', 'Explanation') and l:
                ent[cur_key] = (ent.get(cur_key, '') + ' ' + l).strip()
        if ent.get('输入') or ent.get('Input'):
            examples.append(ent)
    return examples


def parse_constraints(h):
    text = to_text(h)
    m = re.search(r'(?:提示|Constraints)\s*[:：]?\s*\n(.*?)(?:\n\s*(?:进阶|Follow up)|\Z)', text, re.S)
    if not m:
        return []
    cons = []
    for l in m.group(1).split('\n'):
        l = l.strip().strip('-').strip()
        if l and len(l) < 220 and not re.match(r'^(提示|进阶|Follow up)', l):
            cons.append(l)
    return cons


def main():
    os.makedirs(RAW, exist_ok=True)
    problems = json.load(open(os.path.join(DATA09, 'problems.json'), encoding='utf-8'))
    off_p = os.path.join(DATA09, 'official_more.json')
    official = json.load(open(off_p, encoding='utf-8')) if os.path.exists(off_p) else {}

    todo = [p for p in problems if len(p.get('ex', [])) < 1]
    print('need examples:', len(todo), [p['num'] for p in todo])
    for p in todo:
        slug = p['slug']
        raw_p = os.path.join(RAW, slug + '.json')
        if os.path.exists(raw_p):
            raw = json.load(open(raw_p, encoding='utf-8'))
        else:
            q = gql(slug)
            raw = {'slug': slug, 'fid': q['questionFrontendId'], 'cn': q['translatedTitle'],
                   'content': q.get('translatedContent') or ''}
            json.dump(raw, open(raw_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            time.sleep(0.5)
        ex = parse_examples(raw['content'])
        cons = parse_constraints(raw['content'])
        key = slug if slug in official else str(raw['fid'])
        official.setdefault(key, {'fid': raw['fid'], 'cn': raw['cn'], 'slug': slug,
                                  'stmt': p.get('stmt', ''), 'ex': [], 'cons': [], 'tier': 'MORE'})
        official[key]['ex'] = ex
        if cons:
            official[key]['cons'] = cons
        print('   %s %s examples=%d cons=%d' % (p['num'], raw['cn'], len(ex), len(cons)))
        json.dump(official, open(off_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()