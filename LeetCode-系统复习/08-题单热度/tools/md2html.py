#!/usr/bin/env python3
"""把题单卡片 md 转成自包含 HTML（黑底），供 Chrome 无头模式导出 PDF。

只实现卡片用到的 Markdown 子集，不依赖第三方库：
标题 / 代码块 / 表格 / 引用块 / 有序无序列表 / 段落 / 行内 code·粗体·链接。
"""
import html
import re


def inline(text):
    """行内元素：先转义，再还原 code、粗体、链接。"""
    out = html.escape(text, quote=False)
    out = re.sub(r'`([^`]+)`', r'<code>\1</code>', out)
    out = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', out)
    out = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'<em>\2</em>', out)
    out = re.sub(r'\[\[([^\]|]+)\]\]', r'<em>\1</em>', out)
    out = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', out)
    return out


MEMO_HEADINGS = {'三个必背点', '边界', 'OD 里长什么样', '记忆点', '备注', '口诀', '易错'}


def is_table_sep(line):
    return bool(re.fullmatch(r'\s*\|?[\s:|-]+\|[\s:|-]*', line)) and '-' in line


def split_row(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|'):
        line = line[:-1]
    return [c.strip() for c in line.split('|')]


def convert(md):
    lines = md.replace('\r\n', '\n').split('\n')
    out = []
    i = 0
    n = len(lines)

    def flush_list(tag, items):
        if not items:
            return
        out.append('<%s>' % tag)
        for it in items:
            out.append('<li>%s</li>' % inline(it))
        out.append('</%s>' % tag)

    ul, ol = [], []

    while i < n:
        line = lines[i]

        # 原样保留 <style> 块，让黑底样式直接进入 HTML
        if line.lstrip().startswith('<style>'):
            buf = []
            while i < n:
                buf.append(lines[i])
                if '</style>' in lines[i]:
                    i += 1
                    break
                i += 1
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            out.append('\n'.join(buf))
            continue

        if not line.strip():
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            i += 1
            continue

        # 代码块
        m = re.match(r'^\s*```(\w*)\s*$', line)
        if m:
            lang = m.group(1)
            buf = []
            i += 1
            while i < n and not re.match(r'^\s*```\s*$', lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            cls = ' class="lang-%s"' % lang if lang else ''
            out.append('<pre%s><code>%s</code></pre>' % (cls, html.escape('\n'.join(buf), quote=False)))
            continue

        # 标题
        m = re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            level = len(m.group(1))
            text = m.group(2).strip()
            cls = ' class="memo"' if (level == 2 and text in MEMO_HEADINGS) else ''
            out.append('<h%d%s>%s</h%d>' % (level, cls, inline(text), level))
            i += 1
            continue

        # 水平线
        if re.fullmatch(r'\s*(-{3,}|\*{3,}|_{3,})\s*', line):
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            out.append('<hr>')
            i += 1
            continue

        # 引用块
        if line.lstrip().startswith('>'):
            buf = []
            while i < n and lines[i].lstrip().startswith('>'):
                buf.append(re.sub(r'^\s*>\s?', '', lines[i]))
                i += 1
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            out.append('<blockquote>%s</blockquote>'
                       % inline(' '.join(b for b in buf if b.strip())))
            continue

        # 表格
        if line.lstrip().startswith('|') and i + 1 < n and is_table_sep(lines[i + 1]):
            head = split_row(line)
            i += 2
            body = []
            while i < n and lines[i].lstrip().startswith('|'):
                body.append(split_row(lines[i]))
                i += 1
            flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
            t = ['<table><thead><tr>']
            t += ['<th>%s</th>' % inline(c) for c in head]
            t.append('</tr></thead><tbody>')
            for row in body:
                t.append('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in row) + '</tr>')
            t.append('</tbody></table>')
            out.append(''.join(t))
            continue

        # 列表
        m = re.match(r'^\s*[-*+]\s+(.*)$', line)
        if m:
            flush_list('ol', ol); ol = []
            ul.append(m.group(1))
            i += 1
            continue
        m = re.match(r'^\s*\d+[.)]\s+(.*)$', line)
        if m:
            flush_list('ul', ul); ul = []
            ol.append(m.group(1))
            i += 1
            continue

        # 普通段落（合并连续非空行）
        buf = [line]
        i += 1
        while i < n and lines[i].strip() and not re.match(
                r'^\s*(#{1,6}\s|```|>|[-*+]\s|\d+[.)]\s|\|)', lines[i]):
            buf.append(lines[i])
            i += 1
        flush_list('ul', ul); flush_list('ol', ol); ul, ol = [], []
        if len(buf) > 1:
            out.append('<p>%s</p>' % '<br>'.join(inline(b) for b in buf))
        else:
            out.append('<p>%s</p>' % inline(buf[0]))

    flush_list('ul', ul)
    flush_list('ol', ol)
    return '\n'.join(out)


PAGE_CSS = """
<style>
@page { margin: 11mm 12mm; }
html, body { background:#000; color:#eee; margin:0; padding:0;
  font-family:"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:12.5px; line-height:1.55; }
h1 { font-size:22px; color:#fff; border-bottom:2px solid #ffd479;
  padding-bottom:6px; margin:0 0 10px; }
h2 { font-size:14.5px; color:#ffd479; margin:26px 0 8px;
  border-left:3px solid #ffd479; padding-left:8px; }
h2.memo { margin-top:30px; font-size:13.5px; }
h2.memo + p, h2.memo + ol, h2.memo + ul, h2.memo + table {
  font-size:11.5px; line-height:1.55; }
h3 { font-size:13px; color:#fff; margin:12px 0 5px; }
p { margin:6px 0; }
code { background:#161616; color:#ffd479; padding:1px 5px; border-radius:3px;
  font-family:"SF Mono",Menlo,Consolas,monospace; font-size:11.5px; }
pre { background:#0c0c0c; border:1px solid #262626; border-radius:5px;
  padding:10px 12px; overflow-x:auto; margin:10px 0 6px; page-break-inside:avoid; }
pre code { background:none; color:#e8e8e8; padding:0; font-size:11.3px; line-height:1.5; }
blockquote { border-left:3px solid #ffd479; background:#0f0d07; color:#ffd479;
  margin:12px 0; padding:8px 12px; border-radius:0 4px 4px 0; page-break-inside:avoid; }
blockquote strong { color:#fff; }
table { border-collapse:collapse; width:100%; margin:8px 0; font-size:11.8px; }
th { background:#141414; color:#fff; font-weight:600; }
th, td { border:1px solid #2c2c2c; padding:5px 9px; text-align:left; }
tbody tr:nth-child(even) td { background:#080808; }
ul, ol { margin:6px 0; padding-left:22px; }
li { margin:3px 0; }
li::marker { color:#ffd479; }
strong { color:#fff; }
a { color:#6cb6ff; text-decoration:none; }
hr { border:0; border-top:1px solid #262626; margin:14px 0; }
em { color:#9ad7a8; font-style:normal; }
</style>
"""


def to_page(body, title):
    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<title>%s</title>%s</head><body>%s</body></html>'
            % (html.escape(title), PAGE_CSS, body))


if __name__ == '__main__':
    import sys
    src = open(sys.argv[1], encoding='utf-8').read()
    title = re.search(r'^#\s+(.+)$', src, re.M)
    print(to_page(convert(src), title.group(1) if title else 'card'))
