#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 OD-题解/00-OD题解总览.md：63 题的速查表 + 考点分布 + 与 Hot100 母题的挂靠关系。

用法：python3 tools/od_overview.py
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(BASE, 'data', 'od_pack', 'index.json')
OUTDIR = os.path.join(BASE, 'OD-题解')
OUT = os.path.join(OUTDIR, '00-OD题解总览.md')

GROUPS = OrderedDict([
    ('第一梯队 · 纯模拟与字符串（读题即得分，100 分题主力）',
     ['字符串模拟', '模拟题', '几何模拟', '字符串匹配']),
    ('第二梯队 · 计数与线性结构（哈希 / 前缀和 / 窗口）',
     ['哈希计数', '前缀和', '前缀和/贪心', '双指针', '滑动窗口', '双指针/排序']),
    ('第三梯队 · 贪心与栈（OD 最爱考的"想清楚一步"）',
     ['贪心', '贪心/区间', '贪心/DP', '贪心/双指针', '单调栈', '堆/模拟']),
    ('第四梯队 · 数据结构与图（并查集 / 拓扑 / 最小生成树）',
     ['数学/枚举', '数论', '二分', '二分/排序', '位运算', '数学', '博弈/贪心',
      '树', '图/计数', '图/拓扑', '图/搜索', '图/回路与搜索', '最小生成树',
      '并查集', '并查集/DFS']),
    ('第五梯队 · 搜索与 DP（200 分题集中地）',
     ['BFS', '多源BFS', 'DFS/BFS', '动态规划', '递归/DP', '栈与队列', '栈/单调栈',
      '二分查找']),
])


def local_lcs():
    have = set()
    d = os.path.join(BASE, '题解')
    if os.path.isdir(d):
        for f in os.listdir(d):
            m = re.match(r'\d+-(\d+)-', f)
            if m:
                have.add(m.group(1))
    return have


LOCAL_LC = local_lcs()


def ref_cell(r):
    lc = r.get('lc_ref')
    if not lc:
        return '—'
    if lc in LOCAL_LC:
        return 'LC %s ✅有笔记' % lc
    return 'LC %s ⚠️本地无' % lc


def status_of(name):
    path = os.path.join(OUTDIR, name)
    if not os.path.exists(path):
        return '⬜ 缺文件'
    t = open(path, encoding='utf-8').read()
    if '<!-- QA:TODO -->' in t:
        return '⬜ 待补'
    if '已补全' in t:
        return '✅ 完成'
    return '🟡 部分'


def main():
    index = json.load(open(IDX, encoding='utf-8'))
    for it in index:
        it['qa'] = status_of(it['md_name'])
    done = sum(1 for i in index if i['qa'].startswith('✅'))

    o = ['---', 'title: "OD 题解总览（63 题）"', 'kind: "索引"', '---', '', '<style>']
    o.append(themes.get('prism'))
    o.append('</style>')
    o.append('')
    o.append('')
    o.append('# OD 题解总览 · 63 题速查')
    o.append('')
    o.append('> [!abstract] 这个目录是什么')
    o.append('> 同事给的「华为OD机试」包（63 张 2023-08 的 CSDN 专栏截图）OCR 后整理的**独立题库**。')
    o.append('> 与 `题解/`（力扣 Hot100 体系）**并列、互不覆盖** —— 这里只放 OD 的真题包装。')
    o.append('> ')
    o.append('> 进度：**%d / 63 篇已补白话讲解**。' % done)
    o.append('')
    o.append('> [!warning] 使用前必读')
    o.append('> - **时效**：题目发布于 2023-05-31 ~ 2023-08-27，比 [[03-华为OD题单]]（2026-12 CodeSeeking 快照）旧约 3 年。当练手材料，别当押题。')
    o.append('> - **来源**：CSDN 付费专栏《华为OD机考》@清水乐园（371 篇），**自行学习可，勿外传**。')
    o.append('> - **OCR 有损**：每篇第一节是截图识别原文，**照录未校对**；真实题意看第二节白话讲解。')
    o.append('> - **原图在此**：`data/od_pack/images/`，文件名即题名。')
    o.append('')

    # 考点分布
    cnt = Counter(i['topic'] for i in index)
    o.append('## 考点分布')
    o.append('')
    o.append('| 考点 | 题数 |')
    o.append('|---|---|')
    for k, v in cnt.most_common():
        o.append('| %s | %d |' % (k, v))
    o.append('')
    o.append('> [!note] 一句话画像')
    o.append('> 模拟题 + 字符串模拟 + 哈希计数 ≈ **%d 题（%.0f%%）**。'
             % (cnt['模拟题'] + cnt['字符串模拟'] + cnt['哈希计数'],
                100.0 * (cnt['模拟题'] + cnt['字符串模拟'] + cnt['哈希计数']) / len(index)))
    o.append('> OD 的重心不在高级算法，而在**读得懂长题面 + 按规则翻译成代码 + ACM 输入输出不出错**。')
    o.append('')

    # 分组表
    o.append('## 刷题路径（按梯队推进）')
    o.append('')
    assigned = set()
    for gname, topics in GROUPS.items():
        rows = [i for i in index if i['topic'] in topics]
        if not rows:
            continue
        for r in rows:
            assigned.add(r['md_name'])
        o.append('### %s' % gname)
        o.append('')
        o.append('| # | 题目 | 考点 | 内核（一句话） | 挂靠母题 | 讲解 |')
        o.append('|---|---|---|---|---|---|')
        for r in sorted(rows, key=lambda x: x['order']):
            stem = r['md_name'][:-3]
            o.append('| %02d | [[%s]] | %s | %s | %s | %s |' % (
                r['order'], stem, r['topic'], r.get('essence') or '—', ref_cell(r), r['qa']))
        o.append('')
    left = [i for i in index if i['md_name'] not in assigned]
    if left:
        o.append('### 其他')
        o.append('')
        o.append('| # | 题目 | 考点 | 内核 | 讲解 |')
        o.append('|---|---|---|---|---|')
        for r in sorted(left, key=lambda x: x['order']):
            o.append('| %02d | [[%s]] | %s | %s | %s |' % (
                r['order'], r['md_name'][:-3], r['topic'],
                r.get('essence') or '—', r['qa']))
        o.append('')

    # 母题映射汇总
    mapped = [i for i in index if i.get('lc_ref')]
    withnote = [i for i in mapped if i['lc_ref'] in LOCAL_LC]
    o.append('## 与力扣母题的挂靠关系（%d 题）' % len(mapped))
    o.append('')
    o.append('> [!IMPORTANT] 先看这个口径')
    o.append('> 63 题里有 **%d 题**的思路能对上某个力扣题号，但其中**只有 %d 题**在你 `题解/` 的 78 篇里真存在对应笔记。'
             % (len(mapped), len(withnote)))
    o.append('> 剩下 %d 个题号（452 / 151 / 165 / 1584 / 1723 这类）本地并没有写过，'
             '表里标了 ⚠️，别去点空双链。' % (len(mapped) - len(withnote)))
    o.append('>')
    o.append('> 真正能「吃透母题 → 直接收割」的是下面 ✅ 那批。')
    o.append('')
    o.append('这些 OD 题**不用重新学算法**，把对应力扣题解吃透，考场上只是多读 200 字包装。')
    o.append('')
    o.append('| OD 题 | 力扣母题 | 换的什么皮 |')
    o.append('|---|---|---|')
    byref = {}
    for i in mapped:
        byref.setdefault(i['lc_ref'], []).append(i)
    def key(x):
        return (x['lc_ref'] not in LOCAL_LC, int(x['lc_ref']))
    for lc in sorted(byref, key=lambda x: int(x)):
        names = '、'.join('[[%s]]' % b['md_name'][:-3] for b in byref[lc])
        flag = '✅ 题解/ 有同名笔记' if lc in LOCAL_LC else '⚠️ 本地无此笔记'
        o.append('| %s | LC %s（%s） | %s |' % (names, lc, flag, byref[lc][0].get('essence') or '—'))
    o.append('')

    o.append('## 怎么用这个目录')
    o.append('')
    o.append('1. **先读 [[01-ACM输入输出通用模板]]** —— 63 题的读入部分实测：主流是「第一行给 N，后 N 行给数据」，无 EOF 多组输入，数据规模极小（`M≤15`、`N<100` 常见），所以不需要 FastScanner。')
    o.append('2. 按梯队顺序刷，**每篇先看「30 秒速览」→ 直接做 → 再对「二、白话自问自答」**。')
    o.append('3. 每篇第三节是可编译的 ACM 完整代码，**照它的读入写法练手感**，这是这个目录最大的价值。')
    o.append('4. 讲解状态列 ⬜ 的表示白话部分还没补，先看第一节 OCR + 原图。')
    o.append('5. 挂靠列标 ⚠️ 的题号本地没笔记，**优先刷 ✅ 那批**，性价比最高。')
    o.append('')
    o.append('---')
    o.append('')
    o.append('> [!info] 关联')
    o.append('> - 拆解报告（包来源、重合度、考点统计）：见对话产物 `华为OD题库包-拆解报告.md`')
    o.append('> - 力扣体系题解：[[00-题解总览]]、[[05-总题单]]')
    o.append('> - OD 在线判题：[[03-华为OD题单]]（CodeSeeking 277 题，更新更准）')

    open(OUT, 'w', encoding='utf-8').write('\n'.join(o) + '\n')
    print('=> %s（完成 %d/%d）' % (OUT, done, len(index)))


if __name__ == '__main__':
    main()
