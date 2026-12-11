#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 08-题单热度/data/sols.json 里已验证过的 Java 实现，按 slug 抽成参考文件 data/ref.json，
供起草 agent 当正确性锚（可改写为平铺版，但语义不能变）。

用法：python3 tools/extract_ref.py
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
SOLS = os.path.join(os.path.dirname(BASE), '08-题单热度', 'data', 'sols.json')


def main():
    problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))
    sols = json.load(open(SOLS, encoding='utf-8'))
    out = {}
    for p in problems:
        cands = [p['num']]
        s = sols.get(p['num'])
        if not s:
            for k, v in sols.items():
                if isinstance(v, dict) and v.get('slug') == p['slug']:
                    s = v
                    break
        if not s:
            continue
        pick = s.get('speed') or s.get('opt')
        if not pick:
            continue
        out[p['slug']] = {
            'code': pick.get('code', ''),
            'note': pick.get('note', ''),
            'cx': pick.get('cx', ''),
            'tests': (s.get('tests') or [])[:4],
            'memo': s.get('memo') or [],
            'boundary': s.get('boundary', ''),
        }
    json.dump(out, open(os.path.join(DATA, 'ref.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('reference implementations:', len(out), '/', len(problems))
    missing = [p['num'] + ' ' + p['cn'] for p in problems if p['slug'] not in out]
    if missing:
        print('no reference (write from scratch):', len(missing))
        for m in missing:
            print('   ', m)


if __name__ == '__main__':
    main()