#!/usr/bin/env python3
"""生成三份黑底题单 md：

- 01-Hot100热度Top40题单.md
- 02-Hot100核心26题.md
- 03-华为OD题单.md
- 04-OD通关{n}题.md（按覆盖 OD 真题的最小母题集）

热度口径（按你指定的“以华为 OD 热度为主”）：
  1. 主序  = CodeTop 华为面试众包考频（真实出现次数）
  2. 次序  = 华为 OD 真题对这道 Hot100 题的映射次数
  3. 末序  = 力扣站内累计提交量

数据快照都在 data/ 下，重跑本脚本即可复现同一份排名。
用法：python3 build.py
"""
import glob
import json
import os
import re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, 'data')
VAULT_ROOT = os.path.abspath(os.path.join(BASE, '..', '..'))

SNAPSHOT = '2026-12-06'
DIFF_CN = {'EASY': '简单', 'MEDIUM': '中等', 'HARD': '困难'}
LEVEL_CN = {0: '简单', 1: '中等', 2: '困难'}   # CodeSeeking difficulty
CT_LEVEL_CN = {1: '简单', 2: '中等', 3: '困难'}  # CodeTop level

# OD 考点 -> 这套题库自身的备考优先级（按题量占比划分，不是难度评级）
OD_PRIORITY = {
    '模拟': 'P0', '数组和字符串': 'P0', '位运算和数学': 'P0', '哈希表': 'P0',
    '滑动窗口和双指针': 'P0',
    '图': 'P1', '排序算法': 'P1', '普通树': 'P1', '队列与栈': 'P1', '递归和分治': 'P1',
    '前缀和': 'P2', '状压、计数 & 数位问题': 'P2', '广度优先搜索': 'P2',
    '二分查找': 'P2', '线性 & 区间问题': 'P2',
    '贪心算法': 'P3', '深度优先搜索': 'P3', '动态规划基础模型': 'P3',
    '链表': 'P3', '堆': 'P3', '树形、图上、概率 & 博弈问题': 'P3', '其他': '—',
}
SCORE_TAGS = {'100分', '200分', '经典高频母题'}

STYLE = """<style>
/* 本文档自带黑色背景与浅色正文：Obsidian 阅读视图和导出 PDF 都生效 */
:root { color-scheme: dark; }
html, body, .markdown-body, .markdown-preview-view, .markdown-source-view,
.markdown-rendered, main, article, #app-container, section {
  background: #000000 !important; color: #eaeaea !important;
}
.markdown-rendered h1, .markdown-rendered h2, .markdown-rendered h3,
.markdown-rendered h4, .markdown-rendered strong, .markdown-rendered th {
  color: #ffffff !important;
}
.markdown-rendered h1 { border-bottom: 1px solid #262626; padding-bottom: .3em; }
.markdown-rendered h2 { margin-top: 1.6em; border-bottom: 1px solid #1e1e1e; padding-bottom: .25em; }
.markdown-rendered a { color: #6cb6ff !important; text-decoration: none; }
.markdown-rendered code { background: #141414 !important; color: #ffd479 !important; }
.markdown-rendered pre { background: #0d0d0d !important; }
.markdown-rendered pre code { color: #d7d7d7 !important; }
.markdown-rendered blockquote {
  border-left: 3px solid #2f81f7; background: #0a0a0a; color: #c5c5c5;
  padding: .4em .9em; margin-left: 0;
}
.markdown-rendered table { border-collapse: collapse; }
.markdown-rendered th { background: #101010 !important; }
.markdown-rendered th, .markdown-rendered td {
  border: 1px solid #2b2b2b !important; padding: 5px 10px;
}
.markdown-rendered tbody tr:nth-child(even) td { background: #080808 !important; }
.markdown-rendered hr { border-color: #262626; }
mark { background: #1d3b5c !important; color: #eaeaea !important; }

/* 打印 / PDF 导出：强制保留黑色背景，避免浏览器默认丢弃底色 */
@media print {
  @page { margin: 14mm 12mm; }
  html, body, .markdown-body, .markdown-preview-view, .markdown-rendered,
  main, article, section {
    background: #000000 !important; color: #eaeaea !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  .markdown-rendered table { page-break-inside: auto; font-size: 11px; }
  .markdown-rendered tr { page-break-inside: avoid; }
  .markdown-rendered thead { display: table-header-group; }
  .markdown-rendered h2, .markdown-rendered h3 { page-break-after: avoid; }
  .markdown-rendered a { color: #7cc4ff !important; }
}
</style>
"""


def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


def write(name, lines):
    path = os.path.join(BASE, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print(f'写出 {name}  {os.path.getsize(path):,} 字节')


def local_notes():
    """题号 -> 仓库内已有笔记（正式题解优先），把题单直接链到你写过的内容。"""
    index = {}
    for pattern in ('学习文库/算法学习/题目/*/*.md', 'doc-study-v1/题/LeetCode-*.md'):
        for path in sorted(glob.glob(os.path.join(VAULT_ROOT, pattern))):
            posix = path.replace(os.sep, '/')
            hit = (re.search(r'/LeetCode-(\d+)-', posix)
                   or re.search(r'/(\d+)-[A-Z][A-Za-z0-9\-]*\.md$', posix))
            if not hit:
                continue
            label = re.sub(r'^\d+-', '', os.path.basename(path)[:-3])
            rel = os.path.relpath(path, BASE).replace(os.sep, '/')
            index.setdefault(hit.group(1), (label, md_dest(rel)))
    return index


def md_dest(path):
    """路径里的括号和空格会截断 Markdown 链接，这里做最小转义。"""
    return path.replace('(', '%28').replace(')', '%29').replace(' ', '%20')


def note_link(fid, index):
    hit = index.get(str(fid))
    return f'[{hit[0]}]({hit[1]})' if hit else '—'


def lc_url(slug):
    return f'https://leetcode.cn/problems/{slug}/'


def lc_link(row):
    return f'[{row["fid"]}]({lc_url(row["slug"])})'


def strip_links(cell, keep=False):
    pairs = re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', cell or '')
    if not pairs:
        return '—'
    if keep:
        return ' / '.join(f'[{n}]({u})' for n, u in pairs)
    return ' / '.join(n for n, _ in pairs)


def build():
    ranked = load('ranked.json')
    od_map = {k: v for k, v in load('od_map_count.json').items()}
    hot100 = load('hot100.json')
    cs = load('cs_problems.json')
    codetop = {name: load(f'codetop_{name}.json') for name in ('huawei', 'xiaomi')}
    index = local_notes()

    tags = {str(q['questionFrontendId']): '、'.join(
        filter(None, (t.get('nameTranslated') for t in q['topicTags'][:3])))
        for q in hot100}
    freq = {name: {r['fid']: r for r in codetop[name]} for name in codetop}

    rows = [{'sub': r[0], 'ac': r[1], 'fid': r[2], 'cn': r[3], 'group': r[4],
             'diff': DIFF_CN[r[5]], 'slug': r[6], 'od': od_map.get(r[2], 0),
             'hw': freq['huawei'].get(r[2], {}).get('freq') or 0,
             'hw_last': freq['huawei'].get(r[2], {}).get('last') or '',
             'xm': freq['xiaomi'].get(r[2], {}).get('freq') or 0,
             'lctags': tags.get(r[2], '')} for r in ranked]

    # 排序：华为真实考频 -> OD 映射次数 -> 站内累计提交量
    order = sorted(rows, key=lambda r: (-r['hw'], -r['od'], -r['sub']))
    top40 = order[:40]
    core = [r for r in order if r['hw'] >= 4]
    pure = sorted(rows, key=lambda r: -r['sub'])[:40]
    doc02 = f'02-Hot100核心{len(core)}题.md'

    def table(items, with_tags=False):
        head = ['序', '题号', '题目', '难度', 'Hot100 分组', '华为考频', '最近考频',
                '小米考频', 'OD 映射数']
        if with_tags:
            head.append('官方标签')
        head.append('本地笔记')
        out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
        for i, r in enumerate(items, 1):
            cols = [str(i), lc_link(r), r['cn'], r['diff'], r['group'],
                    str(r['hw']) if r['hw'] else '—', r['hw_last'][:7] or '—',
                    str(r['xm']) if r['xm'] else '—', str(r['od']) if r['od'] else '—']
            if with_tags:
                cols.append(r['lctags'])
            cols.append(note_link(r['fid'], index))
            out.append('| ' + ' | '.join(cols) + ' |')
        return out

    def vol_table(items):
        head = ['序', '题号', '题目', '难度', 'Hot100 分组', '站内累计提交', '华为考频', '排名差']
        out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
        hw_rank = {r['fid']: i for i, r in enumerate(order, 1)}
        for i, r in enumerate(items, 1):
            delta = hw_rank[r['fid']] - i
            mark = f'热度口径第 {hw_rank[r["fid"]]} 名（↑{delta}）' if delta > 0 else (
                f'热度口径第 {hw_rank[r["fid"]]} 名（↓{-delta}）' if delta < 0 else '两种口径一致')
            out.append(f'| {i} | {lc_link(r)} | {r["cn"]} | {r["diff"]} | {r["group"]} | '
                       f'{r["sub"]:,} | {r["hw"] or "—"} | {mark} |')
        return out

    hw_list = load('codetop_huawei.json')
    xm_map = {r['fid']: (r['freq'] or 0) for r in load('codetop_xiaomi.json')}
    hot_fids = {r['fid'] for r in rows}
    top_outside = sorted([r for r in hw_list
                          if r['fid'] not in hot_fids and (r['freq'] or 0) >= 3],
                         key=lambda r: -(r['freq'] or 0))

    def outside_table(items):
        head = ['题号', '题目', '难度', '华为考频', '小米考频', '最近考频']
        out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
        for r in items:
            link = (f'[{r["fid"]}]({lc_url(r["slug"])})' if r.get('slug')
                    else f'`{r["fid"]}`')
            out.append(f'| {link} | {r["title"]} | {CT_LEVEL_CN.get(r["level"], "—")} | '
                       f'{r["freq"] or "—"} | {xm_map.get(r["fid"]) or "—"} | '
                       f'{(r["last"] or "")[:7] or "—"} |')
        return out

    # --- OD 母题集分层：01 与 04 共用同一份计算结果 ---
    # ---------- 04 OD 通关母题集 ----------
    slug2fid = {q['titleSlug']: str(q['questionFrontendId']) for q in hot100}
    cs_by_pid = {r['problemId']: r for r in cs}
    hw_by_fid = {r['fid']: r for r in load('codetop_huawei.json')}
    xm_by_fid = {r['fid']: r for r in load('codetop_xiaomi.json')}
    by_fid = {r['fid']: r for r in rows}

    od2hot = {}
    for r in load('hwod_rows.json'):
        pid = re.search(r'OD_\d+', r['url'])
        if not pid:
            continue
        od2hot[pid.group(0)] = {slug2fid[s] for s in
                                re.findall(r'leetcode\.cn/problems/([a-z0-9\-]+)/?', r['hot'])
                                if s in slug2fid}
    mapped_od = {k for k, v in od2hot.items() if v}

    def od_score(pid):
        return next((t['name'] for t in cs_by_pid.get(pid, {}).get('tags', [])
                     if t['name'] in ('100分', '200分')), '未标')

    # 贪心集合覆盖：每步选“新增覆盖 OD 真题最多”的 Hot100 题。
    # 平局依次按华为考频、站内提交量、题号决定，保证多次重跑结果一致。
    def tiebreak(f):
        r = by_fid.get(f, {})
        return (r.get('hw', 0), r.get('sub', 0), -int(f) if str(f).isdigit() else 0)

    remaining, greedy = set(mapped_od), []
    while remaining:
        cnt = Counter(f for k in sorted(remaining) for f in sorted(od2hot[k]))
        fid = max(sorted(cnt), key=lambda f: (cnt[f],) + tiebreak(f))
        hit = {k for k in remaining if fid in od2hot[k]}
        greedy.append({'fid': fid, 'covers': len(hit),
                       'c100': sum(1 for k in hit if od_score(k) == '100分'),
                       'c200': sum(1 for k in hit if od_score(k) == '200分')})
        remaining -= hit

    tier_a = [g for g in greedy if g['covers'] >= 2]
    tier_b = [g for g in greedy if g['covers'] < 2]
    tier_c = sorted([r for r in hw_by_fid.values()
                     if r['fid'] not in by_fid and (r['freq'] or 0) >= 4],
                    key=lambda r: -(r['freq'] or 0))
    a_n, b_n, c_n = len(tier_a), len(tier_b), len(tier_c)
    total_n = a_n + c_n
    n_mapped = len(mapped_od)

    def cover_at(items):
        picked = {g['fid'] for g in items}
        cov = {k for k in mapped_od if od2hot[k] & picked}
        return len(cov), sum(1 for k in cov if od_score(k) == '100分'), \
            sum(1 for k in cov if od_score(k) == '200分')

    unmapped_od = {k for k in od2hot if not od2hot[k]}
    hard_cover = Counter(f for k in mapped_od if od_score(k) == '200分' for f in od2hot[k])
    def od_cat(pid):
        return next((t['name'] for t in cs_by_pid.get(pid, {}).get('tags', [])
                     if t['name'] not in ('100分', '200分', '经典高频母题')), '未标')
    unmap_cats = Counter(od_cat(p) for p in unmapped_od)
    hard_top = [f for f, _ in sorted(hard_cover.items(), key=lambda kv: (-kv[1],) + (-tiebreak(kv[0])[1],))[:5]]
    hard_names = '、'.join(f'#{f} {by_fid[f]["cn"]}' for f in hard_top if f in by_fid)
    OD_DOC = f'04-OD通关{total_n}题'

    # ---------- 01 Hot100 热度 Top 40 ----------
    groups = Counter(r['group'] for r in top40)
    diffs = Counter(r['diff'] for r in top40)
    write('01-Hot100热度Top40题单.md', [STYLE, '', '# Hot100 · 热度 Top 40 题单', '',
        f'> 数据快照 {SNAPSHOT}。排序以 CodeTop 的华为面试众包考频为主（真实出现次数），'
        '同频再按华为 OD 真题映射次数、力扣站内累计提交量降序。', '',
        '## 口径说明', '',
        '| 列 | 含义与来源 |', '|---|---|',
        '| 题目全集 | 力扣官方「LeetCode 热题 100」`top-100-liked`：100 题，17 个分组 |',
        '| 华为考频 | CodeTop 华为题库里该题被标注的出现次数（`company=11`，共 298 题），数值来自真实面试经验投稿 |',
        '| 最近考频 | 该题最近一次被投稿的年月；距今越久说明越可能已退出近期题库 |',
        '| 小米考频 | CodeTop 小米题库（`company=17`，共 132 题），用来区分“通用高频”和“仅华为高频” |',
        '| OD 映射数 | 华为 OD 2026 真题里把该 Hot100 题列为对应原题的次数 |',
        '| 为什么不用官方「出题频率」 | 力扣该列属于 Plus 付费字段，匿名接口只返回空值；'
        'CodeTop 众包考频是目前能匿名拿到的最接近口径 |',
        '| 已知偏差 | CodeTop 靠经验投稿，样本有限（华为 298 题）；OD 映射覆盖机考题库，两者互补而非重复 |',
        '', '## Top 40', '', *table(top40, with_tags=True), '',
        '## 这一层的构成', '',
        f'- 难度分布：简单 {diffs["简单"]} 题 / 中等 {diffs["中等"]} 题 / 困难 {diffs["困难"]} 题。',
        f'- 覆盖 Hot100 分组 {len(groups)} 个，题数最多的是：'
        + '、'.join(f'{g}（{n}）' for g, n in groups.most_common(6)) + '。',
        f'- 华为考频 ≥4 的 {len(core)} 题单独放进 [[{doc02[:-3]}]]，那一份是优先闭卷复现的集合。',
        f'- Top 40 中 {sum(1 for r in top40 if r["hw"])} 题在 CodeTop 华为库出现过，'
        f'{sum(1 for r in top40 if r["xm"])} 题同时被小米考到。',
        '', '## Hot100 之外但被华为高频考到', '',
        f'CodeTop 华为题库共 {len(hw_list)} 题，其中 {sum(1 for r in hw_list if r["fid"] not in hot_fids)} 题不在 Hot100。'
        '下面这些是 Hot100 完全覆盖不到、'
        '但华为考频不低于 3 次的题——只刷 Hot100 会漏掉它们。完整清单与分层见 '
        '[[%s]]。' % OD_DOC, '',
        *outside_table(top_outside), '',
        '## 附录 · 只看站内提交量的 Top 40', '',
        '这份排序完全不看公司考频，只按访问量排。对照能看出哪些题是靠华为热度才进前 40 的：'
        '「排名差」为正说明它访问量并不占优，是面试考频把它抬上来的。', '',
        *vol_table(pure), '', '## 待补充', '',
        '- [ ] 力扣官方「出题频率」数值（Plus 导出后补进来，可校验 CodeTop 的样本偏差）',
        '- [ ] 字节 / 腾讯 / 阿里的同口径考频（CodeTop 支持 `company=1/6/4`，随时可拉）',
        '- [ ] 每题的掌握度标记：A 可闭卷写出 / B 需提示 / C 未开始',
        ''])

    # ---------- 02 Hot100 核心 ----------
    cut = ['| 华为考频 | Hot100 题数 | 累计 |', '|---|---|---|']
    acc = 0
    for k in sorted({r['hw'] for r in order if r['hw']}, reverse=True):
        n = sum(1 for r in order if r['hw'] == k)
        acc += n
        cut.append(f'| {k} 次 | {n} | {acc} |')
    bucket = defaultdict(list)
    for r in core:
        bucket[r['group']].append(r['fid'])
    write(doc02, [STYLE, '',
        f'# Hot100 · 核心 {len(core)} 题（华为考频最高的那一层）', '',
        '> 你要求「列其中频率最高的 20 题，实际多于 20 也可以」。这次直接用 CodeTop 的华为真实考频切开：'
        f'考频 ≥4 恰好 {len(core)} 题，且这一层每一题都被华为考过，没有空值混进来。', '',
        '## 为什么是这个数', '', *cut, '',
        '> 若砍到 20：考频 ≥5 的只有 19 题，第 20 题起全都是同考 4 次的 7 题，'
        '只能从中等热度的题里随机丢掉 6 道，切口没有依据。若取 ≥5：只有 19 题，不到你要的 20 题规模。', '',
        f'## 核心 {len(core)} 题', '', *table(core, with_tags=True), '',
        '## 这一层在练什么', '', '| Hot100 分组 | 题号 |', '|---|---|',
        *[f'| {g} | {"、".join("#" + i for i in ids)} |'
          for g, ids in sorted(bucket.items(), key=lambda kv: -len(kv[1]))], '',
        '## 优先顺序建议', '',
        '1. 先看「最近考频」落在 2026 年的题：'
        + '、'.join(f'#{r["fid"]} {r["cn"]}' for r in core if r['hw_last'].startswith('2026')) + '。',
        '2. 再看小米考频同时非零的题：跨公司通用高频，投入产出最稳。',
        '3. 只有华为高、小米为 0 的题按 OD 专项补，不必当作通用能力线。', '',
        '## 待补充', '',
        '- [ ] 每题的第一次变化与答案确定时刻，按 [[../05-单题流程/单题推导标准卡|单题推导标准卡]] 补',
        '- [ ] 最近一次闭卷复现日期与结果', ''])

    # ---------- 03 华为 OD ----------
    extra = {}
    for r in load('hwod_rows.json'):
        pid = re.search(r'OD_\d+', r['url'])
        if pid:
            extra[pid.group(0)] = r
    by_cat = defaultdict(list)
    for r in cs:
        names = [t['name'] for t in r['tags']]
        cat = next((n for n in names if n not in SCORE_TAGS), '其他')
        r['_cat'] = cat
        r['_score'] = next((n for n in names if re.fullmatch(r'(100|200)分', n)), '—')
        r['_core'] = '经典高频母题' in names
        by_cat[cat].append(r)
    cats = sorted(by_cat.items(), key=lambda kv: (
        OD_PRIORITY.get(kv[0], 'P9') == '—', OD_PRIORITY.get(kv[0], 'P9'), -len(kv[1])))

    def od_row(r):
        url = f'https://www.codeseeking.com/problem/{r["problemId"]}'
        ex = extra.get(r['problemId'], {})
        rate = f'{r["ac"] / r["total"] * 100:.0f}%' if r['total'] else '—'
        return (f'| [{r["title"]}]({url}) | `{r["problemId"]}` | {r["examDate"] or "—"} | '
                f'{r["_score"]} | {LEVEL_CN.get(r["difficulty"], "—")} | {r["total"]} | {rate} | '
                f'{"是" if r["_core"] else "—"} | {strip_links(ex.get("hot", ""), keep=True)} |')

    dated = sorted({r['examDate'] for r in cs if r.get('examDate')})
    lines = [STYLE, '', '# 华为 OD · 机考真题题单', '',
        f'> 直接从 CodeSeeking 公开接口 `GET /api/get-problem-list` 拉全量：{len(cs)} 道题、'
        f'{len(dated)} 个考期（{dated[0]} → {dated[-1]}）。快照落地 {SNAPSHOT}。'
        '比之前用的 GitHub 180 题快照多 97 题，且每题带站内真实提交与通过数。', '',
        '## 怎么用这份题单', '',
        '- OD 考 ACM 模式或核心代码模式，不是力扣的函数签名。每题链接直达 CodeSeeking 判题页，可免费提交。',
        '- 「站内通过率」是 CodeSeeking 自己的 `ac / total`；分母小说明刷题人数少，通过率参考意义有限。',
        '- 「对应 Hot100 原题」来自 180 题快照的映射，只有那 180 题有；它被映射的次数越多，'
        '就是 [[01-Hot100热度Top40题单]] 与 [[%s]] 的排序依据之一。' % doc02[:-3],
        '- P0 → P3 是这套题库按考点题量给的优先级，不是难度。', '',
        '## 考点分布', '',
        '| 优先级 | 考点 | 题数 | 100 分题 | 200 分题 | 无分值 | 占比 |', '|---|---|---|---|---|---|---|']
    for cat, items in cats:
        s100 = sum(1 for r in items if r['_score'] == '100分')
        s200 = sum(1 for r in items if r['_score'] == '200分')
        sn = sum(1 for r in items if r['_score'] == '—')
        lines.append(f'| {OD_PRIORITY.get(cat, "—")} | {cat} | {len(items)} | {s100} | {s200} | {sn} | '
                     f'{len(items) / len(cs) * 100:.1f}% |')
    lines.append(f'| — | **合计** | **{len(cs)}** | '
                 f'**{sum(1 for r in cs if r["_score"] == "100分")}** | '
                 f'**{sum(1 for r in cs if r["_score"] == "200分")}** | '
                 f'**{sum(1 for r in cs if r["_score"] == "—")}** | **100%** |')
    no_score = [r for r in cs if r['_score'] == '—']
    seg = Counter(r['problemId'].split('_')[1][0] for r in no_score if '_' in r['problemId'])
    lines += ['', f'> 无分值的 {len(no_score)} 题全部没有考期字段，题号集中在 '
              + '、'.join(f'`OD_{k}xxx`（{n} 题）' for k, n in seg.most_common())
              + '，属于接口未标注元数据的老题，按考点归入上表。', '',
              '## OD 与 Hot100 的热度交汇', '',
              '两个信号并排看：华为考频是真实面试次数，OD 映射数是新题库里的包装次数。', '',
              '| 序 | 题号 | 题目 | 华为考频 | OD 映射数 | 小米考频 | 难度 |', '|---|---|---|---|---|---|---|']
    for i, r in enumerate([x for x in order if x['hw'] or x['od']][:22], 1):
        lines.append(f'| {i} | {lc_link(r)} | {r["cn"]} | {r["hw"] or "—"} | {r["od"] or "—"} | '
                     f'{r["xm"] or "—"} | {r["diff"]} |')
    core_od = [r for r in cs if r['_core']]
    lines += ['', '## 平台标注「经典高频母题」的 OD 题', '',
        f'CodeSeeking 自己归纳的母题库，共 {len(core_od)} 题：题号连续、提交人数少，属于长期反复出现的老模板变种。', '',
        '| 题目 | 题号 | 考点 | 站内提交 | 通过率 |', '|---|---|---|---|---|']
    for r in sorted(core_od, key=lambda x: -x['total']):
        url = f'https://www.codeseeking.com/problem/{r["problemId"]}'
        rate = f'{r["ac"] / r["total"] * 100:.0f}%' if r['total'] else '—'
        lines.append(f'| [{r["title"]}]({url}) | `{r["problemId"]}` | {r["_cat"]} | '
                     f'{r["total"]} | {rate} |')
    lines += ['', f'## 全部 {len(cs)} 题（按考点分组）', '']
    for cat, items in cats:
        items = sorted(items, key=lambda r: (r['examDate'] or '', r['total']), reverse=True)
        lines += [f'### {cat}（{len(items)} 题 · {OD_PRIORITY.get(cat, "—")}）', '',
            '| 题目 | 题号 | 考期 | 分值 | 难度 | 站内提交 | 通过率 | 母题 | 对应 Hot100 原题 |',
            '|---|---|---|---|---|---|---|---|---|', *[od_row(r) for r in items], '']
    lines += ['## 可核查的取数渠道', '',
        '| 渠道 | 能拿到什么 | 匿名可用 | 入口 |', '|---|---|---|---|',
        '| CodeSeeking 列表 | 华为 OD 完整题单、考期、分值、考点、每题提交/通过数 | 是 | '
        '`GET https://www.codeseeking.com/api/get-problem-list?currentPage=1&limit=100` |',
        '| CodeSeeking 详情 | 单题完整题面、输入输出、样例、时限、核心代码模式开关 | 是（近 8 周题解需 VIP） | '
        '`GET /api/get-problem-detail?problemId=OD_1260` |',
        '| CodeTop | 华为 / 小米等 22 家公司真实面试考频 | 是 | '
        '`GET https://codetop.cc/api/questions?page=1&page_size=100&company=11`（11=华为，17=小米） |',
        '| Datawhale 华为 OD | 题解向分卷清单（精选 100 分题、200 题等） | 是 | '
        '<https://github.com/datawhalechina/huawei-od-python> |',
        '| ermengdu/hwod-2026-guide | 180 题快照 + 考期分值 + Hot100 映射（本文件映射列来源） | 是 | '
        '<https://github.com/ermengdu/hwod-2026-guide> |',
        '| 牛客华为机试 | 老版 HJ 题单约 108 题，与 OD 新题库重叠少 | 页面可取，需解析 | '
        '<https://www.nowcoder.com/ta/huawei> |',
        '| 力扣企业标签 | 官方公司 + 岗位题目筛选 | 否，Plus 付费 | <https://leetcode.cn/company/huawei/> |', '',
        '## 待补充', '',
        '- [ ] 2026-12-02 之后新考期：重跑取数脚本即可增量更新',
        f'- [ ] {sum(1 for r in cs if r["_score"] == "—")} 道无分值题的分值归属',
        '- [ ] 每题的 ACM 输入格式坑点（当前只有题面与通过率）', '']
    write('03-华为OD题单.md', lines)




    def tier_row(i, item, hot_row=None, ct_row=None):
        if hot_row:
            name, diff, link = hot_row['cn'], hot_row['diff'], lc_link(hot_row)
            hw_f, xm_f = hot_row['hw'], hot_row['xm']
        else:
            name = ct_row['title']
            diff = CT_LEVEL_CN.get(ct_row['level'], '—')
            link = f'[{ct_row["fid"]}]({lc_url(ct_row["slug"])})' if ct_row.get('slug') else ct_row['fid']
            hw_f, xm_f = ct_row['freq'] or 0, (xm_by_fid.get(ct_row['fid'], {}).get('freq') or 0)
        fid = (hot_row or ct_row)['fid']
        cols = [str(i), link, name, diff, str(hw_f) if hw_f else '—', str(xm_f) if xm_f else '—']
        if item.get('covers') is not None:
            cols += [str(item['covers']), f"{item['c100']} / {item['c200']}"]
        cols.append(note_link(fid, index))
        return '| ' + ' | '.join(cols) + ' |'

    def tier_table(items, with_cover=False):
        head = ['序', '题号', '题目', '难度', '华为考频', '小米考频']
        if with_cover:
            head += ['新增覆盖 OD 题', '其中 100 分 / 200 分']
        head.append('本地笔记')
        out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
        for i, it in enumerate(items, 1):
            if with_cover:
                out.append(tier_row(i, it, hot_row=by_fid.get(it['fid'])))
            else:
                out.append(tier_row(i, {}, ct_row=it))
        return out

    lines = [STYLE, '', f'# OD 通关 {total_n} 题（最小母题集）', '',
        f'> 目标是「100 题以内，最好 40-60 题混过 OD 算法考试」。这份 = A 层 {a_n} 题 + C 层 {c_n} 题 = '
        f'**{total_n} 题**。选题依据是按覆盖 OD 真题的边际收益贪心算出来的，不是按题目名气挑的。', '',
        '## 为什么是这些题', '',
        f'- **A 层 {a_n} 题**：全部来自 Hot100，是一道能换皮成多道 OD 真题的母题。'
        f'只刷这一层就能命中 {cover_at(tier_a)[0]}/{n_mapped} 道有映射的 OD 真题'
        f'（{cover_at(tier_a)[0] / n_mapped * 100:.0f}%）。判据是「新增覆盖 ≥2 道」。',
        f'- **C 层 {c_n} 题**：不在 Hot100、但 CodeTop 华为考频 ≥4。'
        f'补的是 Hot100 完全覆盖不到的题型（计算器、大数模拟、单调栈变形、二分答案、字典树变形）。',
        f'- **B 层 {b_n} 题（可选）**：A 层之外、每题只新增覆盖 1 道 OD 真题。'
        f'加上它们才能把映射覆盖推到 {n_mapped}/{n_mapped}，但性价比已经很低。', '',
        '## 覆盖曲线（{total} 题这个数字怎么来的）'.replace('{total}', str(total_n)), '',
        '| 刷完 | 覆盖有映射 OD 真题 | 其中 100 分 | 其中 200 分 |', '|---|---|---|---|']
    for n in [5, 10, 15, 20, a_n]:
        h, s1, s2 = cover_at(tier_a[:n])
        lines.append(f'| A 层前 {n} 题 | {h}/{n_mapped}（{h / n_mapped * 100:.0f}%） | {s1} | {s2} |')
    h, s1, s2 = cover_at(greedy)
    lines.append(f'| A + B 全部 {len(greedy)} 题 | {h}/{n_mapped}（{h / n_mapped * 100:.0f}%） | {s1} | {s2} |')
    lines += ['', f'> A 层之后每题只多覆盖 1 道，拐点就在这里；所以剩下的名额给 C 层补盲区，'
              f'比继续堆 Hot100 更划算。', '',
              '## A 层 · Hot100 母题（' + str(a_n) + ' 题）', '',
              '按「新增覆盖 OD 真题数」降序。这一层要求全部闭卷复现。', '',
              *tier_table(tier_a, with_cover=True), '',
              '## C 层 · Hot100 之外但华为高频（' + str(c_n) + ' 题）', '',
              f'OD 快照里有 {len(unmapped_od)} 道真题没有对应 Hot100 原题，考点集中在：'
              + '、'.join(f'{k}（{v}）' for k, v in unmap_cats.most_common(6)) + '。'
              '这一层用来接住它们。', '',
              *tier_table(tier_c), '',
              '## B 层 · 可选补齐（' + str(b_n) + ' 题）', '',
              '想推到全覆盖再做。注意每题只新增覆盖 1 道，练熟 A 层的收益远大于铺开这一层。', '',
              *tier_table(tier_b, with_cover=True), '',
              '## 考场执行提示', '',
              '- OD 是 ACM 模式，读入解析本身就吃时间。A 层写熟之后额外练：多组输入、'
              '逗号加方括号的数组串、按行读取不定长记录。这部分 Hot100 不考但 OD 每题都要写。',
              '- 分值结构决定策略：先把 A 层「其中 100 分」那一列高的题练稳；'
              f'200 分题主要压在这几道母题上（{hard_names}）。',
              '- 遇到没见过包装的题，先回 A 层找同型：区段归并 → #56；多层扩散 → #994 / #102；'
              '计数分组 → #347 / #49；窗口最值 → #239 / #3；拓扑先后 → #207。', '',
              '## 待补充', '',
              '- [ ] 每题的 ACM 输入模板（自己处理 stdin 的写法）',
              '- [ ] 掌握度标记：标完之后可以把 A 层压到 20 题左右',
              '- [ ] 新考期增量：`python3 fetch_data.py` 后重跑 `build.py`，本表覆盖集会自动重算', '']
    write(f'04-OD通关{total_n}题.md', lines)
    for stale in os.listdir(BASE):
        if re.fullmatch(r'04-OD通关\d+题\.md', stale) and stale != f'04-OD通关{total_n}题.md':
            os.remove(os.path.join(BASE, stale))
            print('清理旧版本:', stale)

    hit = sum(1 for r in top40 if note_link(r['fid'], index) != '—')
    print(f'\n校验：Hot100 {len(rows)} 题 | Top40 | 核心 {len(core)} 题 | OD {len(cs)} 题 '
          f'| 考点 {len(by_cat)} 类 | 本地笔记命中 {hit}/40')


if __name__ == '__main__':
    build()
