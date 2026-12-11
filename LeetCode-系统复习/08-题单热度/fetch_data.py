#!/usr/bin/env python3
"""重新拉取三份热度数据到 data/，然后调用 build.py 重生成题单。

全部接口均匿名可用。用法：python3 fetch_data.py
"""
import json
import os
import time
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, 'data')
UA = {'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Chrome/124.0'}

COMPANY_IDS = {'huawei': 11, 'xiaomi': 17}


def get(url, referer=None):
    hdr = dict(UA)
    if referer:
        hdr['referer'] = referer
    return json.loads(urllib.request.urlopen(
        urllib.request.Request(url, headers=hdr), timeout=40).read().decode('utf-8', 'ignore'))


def save(name, obj):
    with open(os.path.join(DATA, name), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(f'  data/{name}  {len(obj) if hasattr(obj, "__len__") else obj} 条')


def leetcode_hot100():
    """官方热题 100 清单 + 站内累计提交量。"""
    html = urllib.request.urlopen(urllib.request.Request(
        'https://leetcode.cn/studyplan/top-100-liked/', headers=UA), timeout=40).read().decode()
    import re
    build = re.search(r'"buildId":"(.*?)"', html).group(1)
    d = get(f'https://leetcode.cn/_next/data/{build}/studyplan/top-100-liked.json')
    det = d['pageProps']['dehydratedState']['queries'][0]['state']['data']['studyPlanV2Detail']
    hot = []
    for g in det['planSubGroups']:
        for q in g['questions']:
            hot.append({**q, 'group': g['name']})
    save('hot100.json', hot)

    stats = get('https://leetcode.cn/api/problems/all/')['stat_status_pairs']
    by_fid = {str(p['stat']['frontend_question_id']): p for p in stats}
    ranked = [[by_fid[str(q['questionFrontendId'])]['stat']['total_submitted'],
               by_fid[str(q['questionFrontendId'])]['stat']['total_acs'],
               str(q['questionFrontendId']), q.get('translatedTitle') or q.get('titleCn') or q['title'],
               q['group'], q['difficulty'], q['titleSlug']]
              for q in hot if str(q['questionFrontendId']) in by_fid]
    save('ranked.json', ranked)


def codetop():
    """CodeTop 公司面试考频。"""
    for name, cid in COMPANY_IDS.items():
        out, page = [], 1
        while True:
            d = get(f'https://codetop.cc/api/questions?page={page}&page_size=100&company={cid}',
                    referer='https://codetop.cc/home')
            rows = d.get('list', [])
            if not rows:
                break
            for r in rows:
                lq = r.get('leetcode') or {}
                out.append({'fid': str(lq.get('frontend_question_id')), 'title': lq.get('title'),
                            'slug': lq.get('slug_title'), 'level': lq.get('level'),
                            'freq': r.get('value'), 'last': (r.get('time') or '')[:10]})
            if len(out) >= d.get('count', 0):
                break
            page += 1
            time.sleep(0.1)
        save(f'codetop_{name}.json', out)


def codeseeking():
    """CodeSeeking 华为 OD 全量题单。"""
    out, page = [], 1
    while True:
        d = get('https://www.codeseeking.com/api/get-problem-list'
                f'?currentPage={page}&limit=100', referer='https://www.codeseeking.com/problems')
        rec = d['data']['records']
        if not rec:
            break
        out += rec
        if len(out) >= int(d['data']['total']):
            break
        page += 1
        time.sleep(0.1)
    save('cs_problems.json', out)


def od_hot100_map():
    """华为 OD 真题 -> Hot100 映射次数（来源 ermengdu/hwod-2026-guide 的 180 题快照）。"""
    url = 'https://raw.githubusercontent.com/ermengdu/hwod-2026-guide/main/README.md'
    text = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode()
    import re
    counts = {}
    rows = []
    for sec in re.split(r'\n### ', text)[1:]:
        cat = sec.split('\n')[0].strip()
        for line in sec.split('\n'):
            m = re.match(r'\|\s*\[([^\]]+)\]\((https://www\.codeseeking\.com/problem/[^)]+)\)\s*'
                         r'\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|', line)
            if not m:
                continue
            row = {'cat': cat, 'name': m.group(1).strip(), 'url': m.group(2).strip(),
                   'term': m.group(3).strip(), 'score': m.group(4).strip(),
                   'similar': m.group(5).strip(), 'hot': m.group(6).strip()}
            rows.append(row)
            for slug in set(re.findall(r'leetcode\.cn/problems/([a-z0-9\-]+)/?', row['hot'])):
                counts[slug] = counts.get(slug, 0) + 1
    # slug -> 题号
    hot = json.load(open(os.path.join(DATA, 'hot100.json'), encoding='utf-8'))
    fid_by_slug = {q['titleSlug']: str(q['questionFrontendId']) for q in hot}
    by_fid = {}
    for slug, n in counts.items():
        if slug in fid_by_slug:
            by_fid[fid_by_slug[slug]] = n
    save('hwod_rows.json', rows)
    save('od_map_count.json', by_fid)


if __name__ == '__main__':
    os.makedirs(DATA, exist_ok=True)
    print('1/4 力扣热题 100')
    leetcode_hot100()
    print('2/4 CodeTop 公司考频')
    codetop()
    print('3/4 CodeSeeking 华为 OD')
    codeseeking()
    print('4/4 OD -> Hot100 映射')
    od_hot100_map()
    print('\n数据已刷新，接着生成题单：')
    os.system(f'python3 "{os.path.join(BASE, "build.py")}"')
