#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""汇总 09-fast-learn/05-总题单.md 主表 78 题的完整数据：
题号 / 中文名 / 英文名 / slug / 难度 / 题干 / 示例 / 约束 / Java 签名。

数据来源（按优先级合并）：
  08-题单热度/data/{official46,official27,cards_text,sigs,sigs27}.json
  09-fast-learn/data/{official_more,sigs_more}.json   （本脚本抓取缺失题后生成）

产物：09-fast-learn/data/problems.json
用法：python3 tools/assemble_problems.py [--fetch]
"""
import json
import os
import re
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA08 = os.path.join(os.path.dirname(BASE), '08-题单热度', 'data')
DATA09 = os.path.join(BASE, 'data')
LIST = os.path.join(BASE, '05-总题单.md')

sys.path.insert(0, os.path.join(os.path.dirname(BASE), '08-题单热度', 'tools'))


def load(name, folder=None):
    p = os.path.join(folder or DATA08, name)
    if not os.path.exists(p):
        return {}
    return json.load(open(p, encoding='utf-8'))


def parse_list():
    """解析总表 78 行。"""
    lines = open(LIST, encoding='utf-8').read().splitlines()
    s = lines.index('## 总表（78 题）')
    e = [i for i, l in enumerate(lines) if l.startswith('## 附录')][0]
    rows = []
    for l in lines[s:e]:
        if not l.startswith('|') or re.match(r'^\|\s*序|^\|\s*-', l):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        m = re.match(r'\[(.+?)\]\((.+?)\)', c[1])
        slug = re.search(r'/problems/([^/]+)/', m.group(2)).group(1)
        rows.append(dict(order=int(c[0]), num=m.group(1), url=m.group(2), slug=slug,
                         cn=c[2], diff=c[3], hw=c[4], recent=c[5], mi=c[6], od=c[7],
                         src=c[8], note=c[9]))
    return rows


def main():
    rows = parse_list()
    hot = load('hot100.json') if os.path.exists(os.path.join(DATA08, 'hot100.json')) else []
    slug2fid = {}
    for h in hot:
        slug2fid[h['titleSlug']] = str(h['questionFrontendId'])

    off46 = load('official46.json')
    off27 = load('official27.json')
    offmore = load('official_more.json', DATA09)
    cards = load('cards_text.json')
    sigs = load('sigs.json')
    sigs27 = load('sigs27.json')
    sigsmore = load('sigs_more.json', DATA09)

    def pick(d, slug, num, fid):
        if fid and fid in d:
            return d[fid]
        if num in d:
            return d[num]
        for k, v in d.items():
            if isinstance(v, dict) and v.get('slug') == slug:
                return v
        return None

    def score(v):
        if not isinstance(v, dict):
            return (-1, -1, -1)
        return (len(v.get('ex') or []), len(v.get('cons') or []), len(v.get('stmt') or ''))

    def best(*vals):
        vals = [v for v in vals if isinstance(v, dict)]
        return max(vals, key=score) if vals else None

    out = []
    missing = []
    for r in rows:
        fid = slug2fid.get(r['slug'])
        # 题干优先用官方题面；官方缺失时才用卡片里的改写版
        official_best = best(pick(off46, r['slug'], r['num'], fid),
                             pick(off27, r['slug'], r['num'], fid),
                             pick(offmore, r['slug'], r['num'], fid))
        st = official_best or pick(cards, r['slug'], r['num'], fid)
        sg = pick(sigs, r['slug'], r['num'], fid) or pick(sigs27, r['slug'], r['num'], fid) \
            or pick(sigsmore, r['slug'], r['num'], fid)

        rec = dict(order=r['order'], num=r['num'], slug=r['slug'], url=r['url'],
                   cn=r['cn'], diff=r['diff'], src=r['src'], hw=r['hw'], recent=r['recent'], mi=r['mi'], od=r['od'])
        rec['stmtSource'] = 'official' if official_best else 'card'
        if st:
            rec['cn'] = st.get('cn') or r['cn']
            rec['stmt'] = st.get('stmt', '')
            rec['ex'] = st.get('ex', [])
            rec['cons'] = st.get('cons', [])
        if sg:
            rec['java'] = sg.get('java', '')
            rec['en'] = sg.get('en', '')
            if sg.get('diff'):
                rec['diffEn'] = sg['diff']
        need = not rec.get('stmt') or not rec.get('java')
        rec['incomplete'] = bool(need)
        if need:
            missing.append(rec)
        out.append(rec)

    os.makedirs(DATA09, exist_ok=True)
    json.dump(out, open(os.path.join(DATA09, 'problems.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    print('assembled %d problems -> data/problems.json' % len(out))
    print('incomplete:', len(missing))
    for m in missing:
        print('   ', m['order'], m['num'], m['cn'], m['slug'],
              '| stmt' if not m.get('stmt') else '', '| java' if not m.get('java') else '')
    return out


if __name__ == '__main__':
    main()