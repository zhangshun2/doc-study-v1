#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抓取 data/problems.json 里还缺题干/签名的题，写入 data/official_more.json 与 data/sigs_more.json。
用法：python3 tools/fetch_missing.py
"""
import json
import os
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA09 = os.path.join(BASE, 'data')
sys.path.insert(0, os.path.join(os.path.dirname(BASE), '08-题单热度', 'tools'))
from fetch_b import gql, parse_content  # noqa: E402


def main():
    problems = json.load(open(os.path.join(DATA09, 'problems.json'), encoding='utf-8'))
    off_p = os.path.join(DATA09, 'official_more.json')
    sig_p = os.path.join(DATA09, 'sigs_more.json')
    official = json.load(open(off_p, encoding='utf-8')) if os.path.exists(off_p) else {}
    sigs = json.load(open(sig_p, encoding='utf-8')) if os.path.exists(sig_p) else {}

    todo = [p for p in problems if p.get('incomplete') and p['slug'] not in
            {v.get('slug') for v in official.values()}]
    print('to fetch:', len(todo))
    for p in todo:
        slug = p['slug']
        try:
            q = gql(slug)
        except Exception as e:
            print('  FAIL', slug, e)
            continue
        stmt, ex, cons = parse_content(q.get('translatedContent') or '')
        key = slug
        official[key] = {'fid': q['questionFrontendId'], 'cn': q['translatedTitle'], 'slug': slug,
                         'stmt': stmt, 'ex': ex, 'cons': cons, 'tier': 'MORE'}
        java = [c['code'] for c in (q.get('codeSnippets') or []) if c['langSlug'] == 'java']
        sigs[key] = {'fid': q['questionFrontendId'], 'cn': q['translatedTitle'], 'slug': slug,
                     'diff': q['difficulty'].capitalize(), 'java': java[0] if java else ''}
        print('  ok', p['num'], q['translatedTitle'], 'ex=%d cons=%d' % (len(ex), len(cons)))
        json.dump(official, open(off_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(sigs, open(sig_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(0.5)
    print('saved:', len(official))


if __name__ == '__main__':
    main()