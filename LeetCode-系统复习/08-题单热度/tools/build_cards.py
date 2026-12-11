#!/usr/bin/env python3
"""把 data/ 里的题面、题解、热度数据拼成 46 张卡片，导出速记版 / 最优版两套 md + PDF。

卡片版式沿用已定稿的 卡片/样板-56-合并区间.md：
  标题 → 元信息行 → 题目 → 一句话记住 → Java → 三个必背点 → 边界 → OD 里长什么样

用法：
    python3 tools/build_cards.py md      # 只生成 md
    python3 tools/build_cards.py pdf     # 生成 md + html，并调 Chrome 导出 PDF
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, '卡片')
sys.path.insert(0, HERE)
import md2html  # noqa: E402
import pdfbookmarks  # noqa: E402

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

DIFF_CN = {'Easy': '简单', 'Medium': '中等', 'Hard': '困难'}

# 力扣改版后的题号/题名，沿用大家熟悉的叫法
DISPLAY = {'剑指 Offer 10- II': ('剑指 10- II', '青蛙跳台阶')}

# 卡片顺序 = 04-OD通关46题.md 的 A 层 28 题 + C 层 18 题
ORDER_A = ['56', '994', '3', '200', '46', '239', '347', '78', '739', '1', '394', '438',
         '102', '208', '146', '2', '198', '560', '207', '416', '84', '49', '763',
         '215', '169', '39', '238', '437',
         '554', '227', '316', '1004', '415', '679', '134', '820', '735', '329',
         '373', '518', '410', '539', '451', '400', '93', '剑指 Offer 10- II']

# B 组 27 题 = 04 题单 B 层（把 OD 映射覆盖推到 114/114 的补齐层）
ORDER_B = ['20', '15', '5', '53', '322', '45', '300', '54', '70', '94', '75', '105',
           '128', '76', '124', '51', '101', '104', '79', '62', '236', '148', '189',
           '142', '41', '543', '295']

GROUPS = {
    'A': {'order': ORDER_A, 'prefix': 'OD通关46题', 'base': 'OD 通关 46 题'},
    'B': {'order': ORDER_B, 'prefix': 'OD-B组27题', 'base': 'OD B 组 27 题'},
}

VERSIONS = {
    'speed': {
        'key': 'speed',
        'file': '-速记版',
        'title': ' · 速记版',
        'java_head': 'Java（速记版）',
        'blurb': ('每道题挑**最好背的那一版**：思路最短、代码行数最少、一眼能复现。'
                  '笔试先写这一版拿分，面试官追问优化再翻最优版。'),
    },
    'opt': {
        'key': 'opt',
        'file': '-最优版',
        'title': ' · 最优时间复杂度版',
        'java_head': 'Java（最优时间复杂度）',
        'blurb': ('每道题给**时间复杂度最优的那一版**；若速记版本身已经最优，'
                  '则直接沿用它并标注「已最优」。两版代码都逐题编译 + 跑用例验证过。'),
    },
    'anno': {
        'key': 'anno',
        'file': '-注解版',
        'title': ' · 注解版（思路讲解 + 逐行标注）',
        'java_head': 'Java（被注解的版本）',
        'blurb': ('每道题三页：**正式内容**（题干 + 答案卡）→ **思路讲解**（为什么这么想）'
                  '→ **代码注解**（完整代码 + 逐行标注）。三页各有主标题，'
                  '侧边目录里两页注解挂在题目条目下的子标题。'),
    },
}

# Obsidian 阅读视图用的黑底样式（与 04-OD通关46题.md 保持一致）
OBSIDIAN_STYLE = """<style>
:root { color-scheme: dark; }
html, body, .markdown-preview-view, .markdown-source-view, .markdown-rendered,
main, article, #app-container { background: #000 !important; color: #eaeaea !important; }
.markdown-rendered h1, .markdown-rendered h2, .markdown-rendered strong,
.markdown-rendered th { color: #fff !important; }
.markdown-rendered h2 { color: #ffd479 !important; }
.markdown-rendered code { background: #141414 !important; color: #ffd479 !important; }
.markdown-rendered pre { background: #0d0d0d !important; }
.markdown-rendered pre code { color: #ddd !important; }
.markdown-rendered blockquote {
  border-left: 3px solid #ffd479; background: #0a0a0a; color: #ffd479; padding: .5em .9em;
}
.markdown-rendered table { border-collapse: collapse; }
.markdown-rendered th { background: #101010 !important; }
.markdown-rendered th, .markdown-rendered td {
  border: 1px solid #2b2b2b !important; padding: 5px 10px;
}
.markdown-rendered tbody tr:nth-child(even) td { background: #080808 !important; }
.markdown-rendered hr { border-color: #262626; }
@media print {
  @page { margin: 11mm 12mm; }
  html, body, .markdown-rendered {
    background: #000 !important; color: #eaeaea !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  .markdown-rendered pre, .markdown-rendered blockquote { page-break-inside: avoid; }
  .markdown-rendered h2 { page-break-after: avoid; }
}
</style>
"""

def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


sols = load('sols.json')
sigs = dict(load('sigs.json'))
sigs.update(load('sigs27.json'))
text = load('cards_text.json')
hw = {r['fid']: r['freq'] for r in load('codetop_huawei.json')}
xm = {r['fid']: r['freq'] for r in load('codetop_xiaomi.json')}
od_names = load('od_names.json')
official = dict(load('official46.json'))
official.update(load('official27.json'))


def meta_line(fid):
    sig = sigs.get(fid, {})
    diff = DIFF_CN.get(sig.get('diff', ''), sig.get('diff', ''))
    line = '`%s` · %s' % (diff, text[fid]['tags'])
    extras = ['华为考频 **%d**' % hw[fid] if fid in hw else '华为考频 —']
    if fid in xm:
        extras.append('小米考频 **%d**' % xm[fid])
    n = len(od_names.get(official[fid]['slug'], []))
    if n:
        extras.append('OD 换皮 **%d** 道' % n)
    return line + ' ｜ ' + ' ｜ '.join(extras)


def anno_md(fid):
    """注解两页：思路讲解页 + 代码逐行标注页，各带独立主标题。返回 [md1, md2]。"""
    s = sols[fid]
    o = official[fid]
    a = s['anno']
    use_opt = s.get('opt') is not None
    sol = s['opt'] if use_opt else s['speed']
    lines = sol['code'].split('\n')

    def lineno(snippet):
        for i, ln in enumerate(lines):
            if snippet in ln:
                return i + 1
        return 0

    disp_id, disp_cn = DISPLAY.get(fid, (fid, o['cn']))
    base_title = '# %s · %s' % (disp_id, disp_cn)
    head1 = [base_title + ' · 思路讲解', '', meta_line(fid), '']
    head2 = [base_title + ' · 代码注解', '', meta_line(fid), '']

    p1 = head1 + ['## 一句话思路', '', '> ' + sol['note'], '', '## 分步推导', '']
    for i, w in enumerate(a['walk'], 1):
        p1.append('%d. %s' % (i, w))
    p1 += ['', '复杂度：%s。' % sol['cx'], '', '## 为什么是它', '', a['why'], '']

    p2 = head2 + ['## 代码（注解基于%s）' % ('最优版' if use_opt else '速记版，已是最优'), '',
                 '```java', sol['code'], '```', '', '## 逐行标注', '']
    for snippet, expl in a['anchors']:
        p2.append('- **L%d** `%s`：%s' % (lineno(snippet), snippet.strip(), expl))
    p2 += ['', '## 易错', '', a['pit'], '']
    return ['\n'.join(p1), '\n'.join(p2)]


def sections_for(fid, ver):
    """一道题渲染成的 md 块列表：速记/最优 1 块，注解 3 块（内容卡 + 两页注解）。"""
    if ver == 'anno':
        return [card_md(fid, 'opt')] + anno_md(fid)
    return [card_md(fid, ver)]


def card_md(fid, ver):
    """单张卡片的 markdown。ver = 'speed' | 'opt'。"""
    conf = VERSIONS[ver]
    s = sols[fid]
    o = official[fid]
    t = text[fid]
    sol = s.get(conf['key'])
    fallback = False
    if not sol:
        sol = s['speed']
        fallback = True

    disp_id, disp_cn = DISPLAY.get(fid, (fid, o['cn']))
    md = ['# %s · %s' % (disp_id, disp_cn), '', meta_line(fid), '',
          '## 题目', '', t['stmt'], '']

    if t['ex']:
        md += ['| 输入 | 输出 |', '|---|---|']
        for inp, outp in t['ex']:
            md.append('| %s | %s |' % (inp, outp))
        md.append('')
    md += ['约束：%s' % t['cons'], '',
           '## 一句话记住', '', '> ' + sol['note'], '',
           '## ' + conf['java_head'], '']
    if fallback:
        md += ['> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。', '']
    md += ['```java', sol['code'], '```', '',
           '复杂度：%s' % sol['cx'], '',
           '## 三个必背点', '']
    for i, m in enumerate(s['memo'], 1):
        md.append('%d. %s' % (i, m))
    md += ['', '## 边界', '', s['boundary'], '',
           '## OD 里长什么样', '', t['od'], '']
    return '\n'.join(md)


def cover_md(conf, group):
    md = ['# ' + GROUPS[group]['base'] + conf['title'], '',
          '> ' + conf['blurb'], '',
          '- 共 **%d 题**。' % len(GROUPS[group]['order']),
          '- 每张卡片 = 题干 + 示例表 + 一句话记住 + Java + 复杂度 + 三个必背点 + 边界 + OD 换皮场景。',
          '- 全部代码用 `javac` 编译并跑过自测用例，可直接照抄。', '',
          '## 目录', '',
          '| 序 | 题号 | 题目 | 难度 | 华为考频 | OD 换皮 |',
          '|---|---|---|---|---|---|']
    for i, fid in enumerate(GROUPS[group]['order'], 1):
        o = official[fid]
        sig = sigs.get(fid, {})
        diff = DIFF_CN.get(sig.get('diff', ''), '')
        freq = hw.get(fid, '—')
        n = len(od_names.get(o['slug'], []))
        disp_id, disp_cn = DISPLAY.get(fid, (fid, o['cn']))
        md.append('| %d | %s | %s | %s | %s | %s |'
                  % (i, disp_id, disp_cn, diff, freq, ('%d' % n) if n else '同族'))
    md.append('')
    return '\n'.join(md)


# PDF 专用紧凑样式：目标是「一张卡片一页」（Letter 可用内容高约 1010px）
COMPACT_CSS = """
<style>
@page { margin: 0; }
html, body { background:#000; color:#eee; margin:0; padding:0;
  -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
body { padding: 24px 38px; box-sizing: border-box; width: 816px; min-height: 1056px; }
html, body {
  font-family:"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:10.6px; line-height:1.42; }
h1 { font-size:17.5px; color:#fff; border-bottom:2px solid #ffd479;
  padding-bottom:3px; margin:0 0 5px; }
h2 { font-size:12.2px; color:#ffd479; margin:13px 0 3px;
  border-left:3px solid #ffd479; padding-left:7px; }
h2.memo { margin-top:18px; font-size:11.4px; }
h2.memo + p, h2.memo + ol, h2.memo + ul, h2.memo + table {
  font-size:9.8px; line-height:1.42; }
h3 { font-size:11px; color:#fff; margin:8px 0 3px; }
p { margin:3px 0; }
code { background:#161616; color:#ffd479; padding:0 4px; border-radius:3px;
  font-family:"SF Mono",Menlo,Consolas,monospace; font-size:9.9px; }
pre { background:#0c0c0c; border:1px solid #262626; border-radius:4px;
  padding:6px 9px; overflow-x:auto; margin:5px 0 3px; page-break-inside:avoid; }
pre code { background:none; color:#e8e8e8; padding:0; font-size:9.7px; line-height:1.36; }
blockquote { border-left:3px solid #ffd479; background:#0f0d07; color:#ffd479;
  margin:9px 0 11px; padding:5px 10px; border-radius:0 4px 4px 0; page-break-inside:avoid; }
blockquote strong { color:#fff; }
table { border-collapse:collapse; width:100%; margin:4px 0; font-size:10px; }
th { background:#141414; color:#fff; font-weight:600; }
th, td { border:1px solid #2c2c2c; padding:2px 7px; text-align:left; }
tbody tr:nth-child(even) td { background:#080808; }
ul, ol { margin:3px 0; padding-left:18px; }
li { margin:1px 0; }
li::marker { color:#ffd479; }
strong { color:#fff; }
a { color:#6cb6ff; text-decoration:none; }
hr { border:0; border-top:1px solid #262626; margin:8px 0; }
em { color:#9ad7a8; font-style:normal; }
.card { page-break-before: always; }
.card.first { page-break-before: auto; }
h1, h2 { page-break-after: avoid; }
</style>
"""


# 卡片超出一页时逐级收缩（.tight → .tight2），保证「一张卡片一页」
TIGHT_CSS = """
<style>
.card.tight { font-size:9.7px; line-height:1.34; }
.card.tight h1 { font-size:16px; margin:0 0 4px; }
.card.tight h2 { font-size:11.2px; margin:9px 0 2px; }
.card.tight h2.memo { margin-top:11px; font-size:10.5px; }
.card.tight h2.memo + p, .card.tight h2.memo + ol, .card.tight h2.memo + ul,
.card.tight h2.memo + table { font-size:9px; line-height:1.34; }
.card.tight pre { padding:5px 8px; margin:4px 0 2px; }
.card.tight pre code { font-size:8.9px; line-height:1.27; }
.card.tight code { font-size:9.1px; }
.card.tight table { font-size:9.2px; margin:3px 0; }
.card.tight th, .card.tight td { padding:1px 6px; }
.card.tight blockquote { margin:4px 0 5px; padding:3px 8px; }
.card.tight ul, .card.tight ol { margin:2px 0; padding-left:16px; }
.card.tight li { margin:0; }

.card.tight2 { font-size:9px; line-height:1.28; }
.card.tight2 h1 { font-size:14.5px; margin:0 0 3px; }
.card.tight2 h2 { font-size:10.4px; margin:7px 0 1px; }
.card.tight2 h2.memo { margin-top:8px; font-size:9.8px; }
.card.tight2 h2.memo + p, .card.tight2 h2.memo + ol, .card.tight2 h2.memo + ul,
.card.tight2 h2.memo + table { font-size:8.4px; line-height:1.28; }
.card.tight2 pre { padding:4px 7px; margin:3px 0 1px; }
.card.tight2 pre code { font-size:8.2px; line-height:1.2; }
.card.tight2 code { font-size:8.5px; }
.card.tight2 table { font-size:8.6px; margin:2px 0; }
.card.tight2 th, .card.tight2 td { padding:1px 5px; }
.card.tight2 blockquote { margin:3px 0 4px; padding:3px 7px; }
.card.tight2 ul, .card.tight2 ol { margin:2px 0; padding-left:15px; }
.card.tight2 li { margin:0; }
</style>
"""

# Chrome 导出 PDF 默认 Letter：612 x 792 pt = 816 x 1056 CSS px（@96dpi）。
# 量高度时把窗口设成「页宽/页高 − @page 边距（左右 10mm、上下 6mm）」，
# 这样 DOM 里的换行位置和打印时一致，量出来的高度才可信。
MM = 96.0 / 25.4
PAGE_WIDTH = int(816 - 2 * 10 * MM)     # ≈ 740px 内容宽
PAGE_BUDGET = int(1056 - 2 * 6 * MM) - 12   # 内容高留 12px 余量，避免临界溢出
MEASURE_JS = ('<script>window.addEventListener("load",function(){var o=[];'
              'document.querySelectorAll("section.card").forEach(function(s,i){'
              'o.push(i+":"+s.offsetHeight)});var d=document.createElement("pre");'
              'd.id="H";d.textContent=o.join(",");document.body.appendChild(d)});</script>')


def build_md(group, ver):
    """生成合并 md（Obsidian 阅读用，黑底）。"""
    conf = VERSIONS[ver]
    order = GROUPS[group]['order']
    cards = [b for fid in order for b in sections_for(fid, ver)]
    doc = OBSIDIAN_STYLE + '\n' + cover_md(conf, group) + '\n'
    doc += '\n'.join('\n---\n\n' + c for c in cards)
    path = os.path.join(OUT, GROUPS[group]['prefix'] + conf['file'] + '.md')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(doc)
    return conf, cards, path


def render_body(conf, group, cards, levels):
    """levels[i] = 第 i 张卡片（含封面）的收缩档：0 常规 / 1 tight / 2 tight2。"""
    def sec(idx, md):
        cls = 'card' + (' first' if idx == 0 else '')
        if levels[idx] == 1:
            cls += ' tight'
        elif levels[idx] >= 2:
            cls += ' tight2'
        return '<section class="%s" id="p%d">%s</section>' % (cls, idx + 1, md2html.convert(md))

    body = sec(0, cover_md(conf, group))
    body += ''.join(sec(i + 1, c) for i, c in enumerate(cards))
    return body


def measure(body, title):
    """Chrome 无头模式量每张卡的实际像素高。"""
    tmp = os.path.join(OUT, '_measure.html')
    md2html.PAGE_CSS = COMPACT_CSS + TIGHT_CSS
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(md2html.to_page(body, title).replace('</body>', MEASURE_JS + '</body>'))
    p = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--dump-dom',
                        '--virtual-time-budget=8000',
                        '--window-size=%d,%d' % (PAGE_WIDTH, PAGE_BUDGET + 200),
                        'file://' + tmp], capture_output=True, text=True)
    os.remove(tmp)
    m = re.search(r'<pre id="H">([^<]*)</pre>', p.stdout)
    if not m:
        return []
    return [int(x.split(':')[1]) for x in m.group(1).strip().split(',') if ':' in x]


def fit_levels(conf, group, cards):
    """两轮测量：先常规档，超高的降一档再测，仍超的降到 tight2。"""
    levels = [0] * (len(cards) + 1)
    for _ in range(3):
        hs = measure(render_body(conf, group, cards, levels), conf['title'])
        if not hs:
            print('  警告：高度测量失败，退回常规档')
            return levels
        overflow = [i for i, h in enumerate(hs) if h > PAGE_BUDGET and levels[i] < 2]
        if not overflow:
            return levels
        for i in overflow:
            levels[i] += 1
    return levels


def build_pdf(group, ver):
    conf = VERSIONS[ver]
    order = GROUPS[group]['order']
    cards = [b for fid in order for b in sections_for(fid, ver)]
    levels = fit_levels(conf, group, cards)
    body = render_body(conf, group, cards, levels)
    html_path = os.path.join(OUT, GROUPS[group]['prefix'] + conf['file'] + '.html')
    md2html.PAGE_CSS = COMPACT_CSS + TIGHT_CSS
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(md2html.to_page(body, conf['title']))
    pdf_path = os.path.join(OUT, GROUPS[group]['prefix'] + conf['file'] + '.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + pdf_path, 'file://' + html_path],
                   check=True, capture_output=True)
    with open(pdf_path, 'rb') as f:
        pages = len(re.findall(rb'/Type\s*/Page[^s]', f.read()))
    os.remove(html_path)
    # 每张 section 打印时恰好一页（总页数 == section 数已校验），页码即序号
    if pages != len(cards) + 1:
        raise RuntimeError('页数 %d 与区块数 %d 不符，书签页码不可信' % (pages, len(cards) + 1))
    step = 3 if ver == 'anno' else 1
    items = [(GROUPS[group]['base'] + conf['title'], 1)]
    for i, fid in enumerate(order):
        disp_id, disp_cn = DISPLAY.get(fid, (fid, official[fid]['cn']))
        name = '%02d · %s · %s' % (i + 1, disp_id, disp_cn)
        items.append((name, 2 + i * step))
        if ver == 'anno':
            items.append(('%s · 思路讲解' % name, 3 + i * step, 1))
            items.append(('%s · 代码注解' % name, 4 + i * step, 1))
    n = pdfbookmarks.add_bookmarks(pdf_path, items)
    tightened = [order[(i - 1) // step] for i, lv in enumerate(levels) if lv and i > 0]
    return pdf_path, pages, tightened, n


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'md'
    jobs = sys.argv[2:] or ['A:speed', 'A:opt', 'A:anno', 'B:speed', 'B:opt', 'B:anno']
    for job in jobs:
        group, ver = job.split(':')
        _, _, path = build_md(group, ver)
        print('md  ->', path)
        if mode == 'pdf':
            p, n, tight, bm = build_pdf(group, ver)
            print('pdf ->', p, '(%d 页, %d 条书签)' % (n, bm))
            if tight:
                print('      收缩排版的题：', '、'.join(tight))
