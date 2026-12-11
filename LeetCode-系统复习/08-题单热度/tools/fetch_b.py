#!/usr/bin/env python3
"""抓 B 组 27 题的官方题干 / 示例 / 约束 / Java 签名到 data/official27.json 与 data/sigs27.json。

用法：python3 tools/fetch_b.py
"""
import html
import json
import os
import re
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), 'data')

B27 = [
    ('20', 'valid-parentheses'), ('15', '3sum'), ('5', 'longest-palindromic-substring'),
    ('53', 'maximum-subarray'), ('322', 'coin-change'), ('45', 'jump-game-ii'),
    ('300', 'longest-increasing-subsequence'), ('54', 'spiral-matrix'),
    ('70', 'climbing-stairs'), ('94', 'binary-tree-inorder-traversal'),
    ('75', 'sort-colors'), ('105', 'construct-binary-tree-from-preorder-and-inorder-traversal'),
    ('128', 'longest-consecutive-sequence'), ('76', 'minimum-window-substring'),
    ('124', 'binary-tree-maximum-path-sum'), ('51', 'n-queens'),
    ('101', 'symmetric-tree'), ('104', 'maximum-depth-of-binary-tree'),
    ('79', 'word-search'), ('62', 'unique-paths'),
    ('236', 'lowest-common-ancestor-of-a-binary-tree'), ('148', 'sort-list'),
    ('189', 'rotate-array'), ('142', 'linked-list-cycle-ii'),
    ('41', 'first-missing-positive'), ('543', 'diameter-of-binary-tree'),
    ('295', 'find-median-from-data-stream'),
]

QUERY = '''query q($slug: String!) {
  question(titleSlug: $slug) {
    questionFrontendId translatedTitle translatedContent difficulty
    codeSnippets { langSlug code }
  }
}'''


def gql(slug):
    body = json.dumps({'query': QUERY, 'variables': {'slug': slug}}).encode()
    req = urllib.request.Request('https://leetcode.cn/graphql', data=body, headers={
        'content-type': 'application/json', 'user-agent': 'Mozilla/5.0',
        'referer': 'https://leetcode.cn/studyplan/top-100-liked/'})
    return json.loads(urllib.request.urlopen(req, timeout=30).read().decode())['data']['question']


def clean_para(s):
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()


def parse_content(h):
    """把 translatedContent 拆成 (题干, 示例[[in,out]], 约束[])。逐行解析，兼容 <pre> 与 <p> 两种示例排版。"""
    txt = re.sub(r'<sup>(.*?)</sup>', r'^\1', h)
    txt = re.sub(r'</(p|li|pre|div|h3)>', '\n', txt)
    txt = re.sub(r'<br\s*/?>', '\n', txt)
    txt = re.sub(r'</?[a-zA-Z][^>]*?>', '', txt)   # 只认真标签，避免吃掉裸写的 <=
    txt = html.unescape(txt).replace('\xa0', ' ')
    stmt, examples, cons = [], [], []
    mode = 'stmt'          # stmt / ex / cons
    pending_in = None
    expect_out = False
    for raw in txt.split('\n'):
        line = raw.strip()
        if not line:
            continue
        if re.match(r'^(示例|Example)', line):
            mode = 'ex'
            continue
        if re.match(r'^(提示|Constraints)', line):
            mode = 'cons'
            continue
        if mode == 'ex':
            m = re.match(r'^(输入|Input)\s*[:：]?\s*(.*)$', line)
            if m:
                pending_in = m.group(2) or ''
                continue
            m = re.match(r'^(输出|Output)\s*[:：]?\s*(.*)$', line)
            if m:
                if m.group(2):
                    if pending_in is not None:
                        examples.append([pending_in, m.group(2)])
                    pending_in = None
                else:
                    expect_out = True          # 输出内容在下一行
                continue
            if re.match(r'^(解释|Explanation)', line):
                pending_in = None
                expect_out = False
                continue
            if expect_out:
                if pending_in is not None:
                    examples.append([pending_in, line])
                pending_in = None
                expect_out = False
                continue
            if pending_in is not None:          # 输入跨行（如类调用序列）
                pending_in = (pending_in + ' ' + line).strip()
                continue
            continue                            # 示例区杂散行（解释正文等）直接丢
        if mode == 'cons':
            if re.match(r'^(进阶|Follow up)', line):
                continue
            for part in re.split(r'\n|\t', line):
                part = part.strip()
                if part:
                    cons.append(part)
            continue
        if re.match(r'^(输入|输出|解释|Input|Output)\s*[:：]', line):
            continue
        stmt.append(line)
    return re.sub(r'\s+', ' ', ' '.join(stmt)).strip(), examples, cons


def main():
    official, sigs = {}, {}
    for fid, slug in B27:
        q = gql(slug)
        stmt, ex, cons = parse_content(q['translatedContent'] or '')
        official[fid] = {'fid': fid, 'cn': q['translatedTitle'], 'slug': slug,
                         'stmt': stmt, 'ex': ex, 'cons': cons, 'tier': 'B'}
        java = [c['code'] for c in q['codeSnippets'] if c['langSlug'] == 'java']
        sigs[fid] = {'fid': fid, 'cn': q['translatedTitle'], 'slug': slug,
                     'diff': q['difficulty'].capitalize(),
                     'java': java[0] if java else ''}
        print(fid, q['translatedTitle'], 'ex=%d cons=%d' % (len(ex), len(cons)))
        time.sleep(0.4)
    with open(os.path.join(DATA, 'official27.json'), 'w', encoding='utf-8') as f:
        json.dump(official, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, 'sigs27.json'), 'w', encoding='utf-8') as f:
        json.dump(sigs, f, ensure_ascii=False, indent=1)
    print('saved official27.json / sigs27.json')


if __name__ == '__main__':
    main()
