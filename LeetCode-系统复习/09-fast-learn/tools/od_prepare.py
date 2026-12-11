#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 OD 题库包的 OCR 文本清洗、切段，落地到 data/od_pack/ocr/。

输入：scratch/per_problem.json + scratch/per_problem/*.txt（由 ocr 工具产出）
输出：data/od_pack/ocr/<题名>.json   每题结构化字段（题干/输入/输出/用例/解析/代码）
      data/od_pack/index.json        全部题目清单

清洗原则：只归一化「全角标点→半角、去掉行号、剔除 CSDN 噪声行」这类字符层面问题，
不改写任何文字内容。OCR 错字（「电着」应为「电箱」）保留原样，交给题解正文说明。
"""
import json
import os
import re
import shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))       # 09-fast-learn
OUT = os.path.join(BASE, 'data', 'od_pack', 'ocr')
SCRATCH = os.path.join(os.path.expanduser('~'), '.gemini', 'antigravity', 'brain',
                       '4b658fb4-c4a1-4c6f-aa56-bff3da61348a', 'scratch')

CODE_MAP = {
    '（': '(', '）': ')', '｛': '{', '｝': '}', '［': '[', '］': ']',
    '【': '[', '】': ']', '；': ';', '，': ',', '：': ':',
    '「': '"', '」': '"', '『': "'", '』': "'",
    '＂': '"', '＇': "'", '＝': '=', '＞': '>', '＜': '<', '｜': '|',
    '＆': '&', '＋': '+', '－': '-', '＊': '*', '／': '/', '％': '%',
    '！': '!', '＃': '#', '＄': '$', '＠': '@', '＿': '_', '｀': '`',
    '　': ' ', ' ': ' ', '﹁': '[', '﹂': ']', '﹃': '[', '﹄': ']',
    'Ｑ': '', 'ＱＱ': '',
}
TXT_MAP = {' ': ' ', '　': ' ', 'Ｑ': ''}

GARBAGE = [
    r'^原创[】\]]?$', r'^版权$', r'^©', r'^•\s*\d+\s*禽?收藏', r'^分类专栏',
    r'^¥\s*\d', r'^\d+\s*订阅', r'^\d+\s*篇文章', r'^已订[阅说]',
    r'^OD\s*华为OD机考', r'^华为OD机考\s*分类专栏', r'^CSDN',
    r'^开发语言(算法机考)?$', r'^文育?知识点与官方知识档案匹配',
    r'^可进一步学习相关知[河词]', r'^[¥＄]\s*\d', r'^于20\d\d-\d\d-\d\d发布',
    r'^•\s*于20\d\d',
]
GARBAGE_RE = [re.compile(p) for p in GARBAGE]

# OCR 常见错字纠正（只改确定性极高的形近/音近错字，不改写内容）
TITLE_FIX = {
    '土兵过河': '士兵过河',
    '跳房子I1': '跳房子II',
    '人数最多站点': '人数最多的站点',
    '识图谱新词挖掘': '知识图谱新词挖掘',
    '宜居星球改造计划': '宜居星球改造计划',
}
# 按原始文件名强制指定标题（重名、括号被截断、语言后缀冗杂的题）
TITLE_BY_STEM = {
    '简单的自动曝光 （c语言）': '简单的自动曝光（C语言版）',
    '最优高铁城市修建方案': '最优高铁城市修建方案',
}

SECTIONS = ['题目描述', '输入描述', '输出描述', '用例', '说明', '提示', '约束', '备注',
            '题目解析', '解题思路', '参考代码', '代码实现']

CODE_HEAD = re.compile(r'(import\s+java|public\s+class|class\s+Main|void\s+main|'
                       r'#include|function\s+\w+\s*\(|const\s+\w+\s*=|def\s+\w+\()')


def norm_code(s):
    for k, v in CODE_MAP.items():
        s = s.replace(k, v)
    lines = [ln for ln in s.split('\n') if not re.match(r'^\s*\d{1,3}\s*$', ln)]
    return '\n'.join(lines)


def clean_lines(text):
    out = []
    for ln in text.split('\n'):
        raw = ln.rstrip()
        t = raw.strip()
        if not t:
            if out and out[-1] != '':
                out.append('')
            continue
        if any(r.match(t) for r in GARBAGE_RE):
            continue
        for k, v in TXT_MAP.items():
            t = t.replace(k, v)
        out.append(t)
    return '\n'.join(out).strip()


def split_code(body):
    lines = body.split('\n')
    start = None
    for i, ln in enumerate(lines):
        if CODE_HEAD.search(ln):
            start = i
            break
    if start is None:
        for i, ln in enumerate(lines):
            if ln.strip() in ('Java', 'java', 'C语言', 'c语言', 'C++'):
                start = i + 1
                break
    if start is None:
        return body, '', None
    head = '\n'.join(lines[start:start + 14])
    lang = 'java'
    if '#include' in head or 'printf' in head:
        lang = 'c'
    elif 'function ' in head or 'console.log' in head:
        lang = 'js'
    prose = '\n'.join(lines[:start])
    code = norm_code('\n'.join(lines[start:]))
    code = re.split(r'文育?知识点与官方知识档案匹配', code)[0]
    return prose.strip(), code.strip(), lang


def split_sections(prose):
    hits = []
    for s in SECTIONS:
        for m in re.finditer(re.escape(s), prose):
            hits.append((m.start(), s))
    hits.sort()
    dedup = []
    for pos, s in hits:
        if dedup and pos == dedup[-1][0]:
            if len(s) > len(dedup[-1][1]):
                dedup[-1] = (pos, s)
            continue
        if dedup and pos - dedup[-1][0] < len(dedup[-1][1]):
            continue
        dedup.append((pos, s))
    res = {}
    for i, (pos, s) in enumerate(dedup):
        j = dedup[i + 1][0] if i + 1 < len(dedup) else len(prose)
        txt = prose[pos + len(s):j].strip(' \n:：')
        if s not in res and txt:
            res[s] = txt
    return res


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = json.load(open(os.path.join(SCRATCH, 'per_problem.json'), encoding='utf-8'))
    index = []
    for r in meta:
        stem = r['file']
        src = os.path.join(SCRATCH, 'per_problem', stem + '.txt')
        if not os.path.exists(src):
            print('  !! 缺 OCR 原文:', stem)
            continue
        body = clean_lines(open(src, encoding='utf-8').read())
        prose, code, lang = split_code(body)
        secs = split_sections(prose)
        title = re.sub(r'\s*[（(]\s*(Java|java|C|c|C\+\+|语言|Python)?\s*[)）]?\s*$', '',
                       r['title']).strip().rstrip('（(').strip() or stem
        title = title.replace('简单的自动曝光 ', '简单的自动曝光、平均像素值').strip('、')
        title = TITLE_FIX.get(title, title)
        title = TITLE_FIX.get(stem, title)
        title = TITLE_BY_STEM.get(stem, title)
        if stem == '最大数字1':
            title = '最大数字（变体）'
        tag = (re.search(r'[（(]\s*(Java|C|c|Python)\s*[)）]', stem) or
               re.search(r'[（(]\s*(Java|C|c|Python)\s*[)）]', r['title']))
        safe = re.sub(r'[/\\:*?"<>|]', '-', title).strip()
        rec = {
            'file': stem, 'title': title, 'slug': safe, 'md_name': safe + '.md',
            'lang_tag': tag.group(1) if tag else None, 'date': r['date'],
            'sections': secs, 'code': code, 'code_lang': lang, 'raw': body,
            'origin_title': r['title'],
        }
        json.dump(rec, open(os.path.join(OUT, safe + '.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        item = {k: rec[k] for k in ('file', 'title', 'slug', 'md_name', 'lang_tag', 'date')}
        item.update({'has_code': bool(code), 'code_lang': lang,
                     'has_desc': '题目描述' in secs, 'has_input': '输入描述' in secs,
                     'has_case': '用例' in secs, 'sections': list(secs.keys()),
                     'rawlen': len(body)})
        index.append(item)
    index.sort(key=lambda x: x['file'])
    json.dump(index, open(os.path.join(BASE, 'data', 'od_pack', 'index.json'), 'w',
                          encoding='utf-8'), ensure_ascii=False, indent=1)
    print('=> %d 题清洗完毕 -> %s' % (len(index), OUT))
    print('   缺代码: %d   缺题目描述: %d   缺输入描述: %d   有用例: %d' % (
        sum(1 for i in index if not i['has_code']),
        sum(1 for i in index if not i['has_desc']),
        sum(1 for i in index if not i['has_input']),
        sum(1 for i in index if i['has_case'])))
    dst = os.path.join(BASE, 'data', 'od_pack', 'ocr_all_raw.txt')
    if os.path.exists(os.path.join(SCRATCH, 'ocr_out', 'all.txt')):
        shutil.copy(os.path.join(SCRATCH, 'ocr_out', 'all.txt'), dst)
    # 原始截图一并归档，避免 brain 目录被清理后无据可查
    img_src = os.path.join(SCRATCH, 'od_pack', '华为OD机试')
    img_dst = os.path.join(BASE, 'data', 'od_pack', 'images')
    if os.path.isdir(img_src):
        os.makedirs(img_dst, exist_ok=True)
        n = 0
        for f in os.listdir(img_src):
            if f.lower().endswith('.jpg'):
                d = os.path.join(img_dst, f)
                if not os.path.exists(d):
                    shutil.copy(os.path.join(img_src, f), d)
                    n += 1
        print('   新增归档截图: %d 张 -> %s' % (n, img_dst))


if __name__ == '__main__':
    main()
