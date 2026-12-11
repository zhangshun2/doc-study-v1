#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 OD-题解/ 的骨架：一题一 md，含 frontmatter + 主题 CSS + 30秒速览 + OCR 原文。

「白话自问自答」一节留 `<!-- QA:TODO -->` 占位，由 od_fanout.py 驱动 agent 补全。
重复运行会覆盖骨架，但已补全的 QA 内容会被保留（幂等）。

用法：python3 tools/od_render.py            # 生成全部骨架
      python3 tools/od_render.py --only 机房布局
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))       # 09-fast-learn
IDX = os.path.join(BASE, 'data', 'od_pack', 'index.json')
OCR = os.path.join(BASE, 'data', 'od_pack', 'ocr')
OUT = os.path.join(BASE, 'OD-题解')
QA_MARK = '<!-- QA:TODO -->'

SEC_ORDER = ['题目描述', '输入描述', '输出描述', '用例', '说明', '提示', '约束', '备注',
             '题目解析', '解题思路', '参考代码', '代码实现']
SEC_LABEL = {
    '题目描述': '题目描述', '输入描述': '输入描述', '输出描述': '输出描述',
    '用例': '样例（OCR 顺序混乱，输入/输出标签常粘连）',
    '说明': '说明 / 备注（OCR 粘连严重，可能混入代码与噪声）',
    '提示': '提示', '约束': '约束', '备注': '备注',
    '题目解析': '原文解析（OCR）', '解题思路': '原文思路（OCR）',
    '参考代码': '原文参考代码小节（OCR）', '代码实现': '原文代码小节（OCR）',
}


def fence_len(text):
    """代码围栏至少 3 个反引号；若正文里出现 3 连反引号则加长。"""
    n = 3
    while ('`' * n) in text:
        n += 1
    return n


def block(text, lang=''):
    text = (text or '').strip()
    n = fence_len(text + lang)
    return ('%s%s\n%s\n%s' % ('`' * n, lang, text, '`' * n)) if text else ''


def render_head(p):
    ref = p.get('lc_ref')
    lines = [
        '---',
        'odOrder: %d' % p['order'],
        'title: "%s"' % p['title'].replace('"', "'"),
        'topic: "%s"' % p['topic'],
        'essence: "%s"' % (p.get('essence') or '').replace('"', "'"),
        'lcRef: "%s"' % (ref or ''),
        'ocrDate: "%s"' % (p.get('date') or ''),
        'source: "CSDN 专栏《华为OD机考》@清水乐园（2023-08）"',
        'status: "待补白话讲解"',
        '---',
        '',
    ]
    return lines


def body(p, rec):
    secs = rec['sections']
    o = []
    o += render_head(p)
    o.append('<style>')
    o.append(themes.get('prism'))
    o.append('</style>')
    o.append('')
    o.append('')
    o.append('# %02d · %s' % (p['order'], p['title']))
    o.append('')
    o.append('> [!abstract] 30 秒速览')
    o.append('> - **考点**：%s ｜ **内核**：%s' % (p['topic'], p.get('essence') or '（见下文）'))
    if p.get('lc_ref'):
        o.append('> - **可挂靠母题**：力扣 LC %s —— 你已有的题解笔记里就是这套骨架，本题只是换了层包装' % p['lc_ref'])
    else:
        o.append('> - **可挂靠母题**：无直接对应，属于 OD 特有的「长题面 + 按规则翻译」型')
    o.append('> - **来源**：2023-08 CSDN 专栏截图（作者 清水乐园），**非最新考期**，当练手用')
    o.append('')
    o.append('> [!warning] 关于下面的「OCR 原文」')
    o.append('> 这份题面是从 **截图** 里用 macOS Vision 识别出来的，**没有人工校对过**。已知问题：')
    o.append('> - 全角标点混进正文、代码缩进丢失、行号残留；')
    o.append('> - 形近/音近错字（例：「电着」应为「电箱」、「1」与「l」互串、「O」与「0」互串）；')
    o.append('> - 「用例」小节的**输入/输出标签常常粘连错位**，数字和说明混排。')
    o.append('> ')
    o.append('> **原文照录、不改一字**，真实含义在后面的「白话自问自答」里讲清楚。')
    o.append('> 需要精确题面时，去 `data/od_pack/images/` 看原图（文件名即题名）。')
    o.append('')

    # 原始截图定位
    o.append('## 一、题干（OCR 原文照录）')
    o.append('')
    o.append('> 原图：`data/od_pack/images/%s.jpg`' % rec['file'])
    o.append('')
    hit = [s for s in SEC_ORDER if secs.get(s)]
    for s in hit:
        o.append('### %s' % SEC_LABEL.get(s, s))
        o.append('')
        o.append(secs[s].strip())
        o.append('')

    code = (rec.get('code') or '').strip()
    if code:
        o.append('### 参考代码（OCR，**不能直接编译**）')
        o.append('')
        o.append('> 原博客给的是完整 ACM 版（`public class Main` + `Scanner`）。')
        o.append('> OCR 把括号、变量名、`sc` 大小写都搞坏了，**当思路参考可以，别指望跑起来**。')
        o.append('> 可编译版本见第三节。')
        o.append('')
        o.append(block(code, 'java'))
        o.append('')

    missing = [s for s in ('题目描述', '输入描述', '输出描述') if not secs.get(s)]
    if missing:
        o.append('> [!note] OCR 未识别出以下小节：%s（原图里可能有，需看图确认）' % '、'.join(missing))
        o.append('')

    o.append('---')
    o.append('')
    o.append('## 二、白话自问自答')
    o.append('')
    o.append(QA_MARK)
    o.append('')
    o.append('---')
    o.append('')
    o.append('## 三、考场版（ACM 模式，可编译）')
    o.append('')
    o.append('待补：结合「一、」的读入形态给出 `public class Main` 完整代码，并在「四」逐行念一遍。')
    o.append('')
    o.append('## 四、易错点与自测')
    o.append('')
    o.append('待补。')
    o.append('')
    o.append('---')
    o.append('')
    o.append('> [!info] 关联')
    o.append('> - ACM 输入输出壳：[[01-ACM输入输出通用模板]]')
    o.append('> - 本目录总览：[[00-OD题解总览]]')
    if p.get('lc_ref'):
        o.append('> - 母题（力扣编号 %s）：去 [[05-总题单]] 查对应题解' % p['lc_ref'])
    return '\n'.join(o) + '\n'


def main():
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    index = json.load(open(IDX, encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for p in index:
        if only and only not in (p['title'], p['slug'], p['file'], str(p['order'])):
            continue
        rec = json.load(open(os.path.join(OCR, p['slug'] + '.json'), encoding='utf-8'))
        path = os.path.join(OUT, p['md_name'])
        new = body(p, rec)
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if old and QA_MARK not in old:
            # 已补全过讲解，不覆盖（除非 --force）
            if '--force' not in sys.argv:
                print('  skip（已补全）', p['md_name'])
                continue
        # 保留旧文件里已写好的 QA 段落
        if old and QA_MARK not in old:
            m = re.search(r'(## 二、白话自问自答\n\n)(.*?)(\n\n---\n\n## 三、)', old, re.S)
            if m and m.group(2).strip():
                new = new.replace(QA_MARK, m.group(2))
        open(path, 'w', encoding='utf-8').write(new)
        n += 1
        print('  生成', p['md_name'])
    print('=> 骨架 %d 篇 -> %s' % (n, OUT))


if __name__ == '__main__':
    main()
