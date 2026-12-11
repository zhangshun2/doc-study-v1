#!/usr/bin/env python3
"""给 Chrome 导出的 PDF 追加侧边书签（Outlines），用增量更新，不重写原文件。

用法（库形式）：
    from pdfbookmarks import add_bookmarks
    add_bookmarks('out.pdf', [('目录', 1), ('01 · 56 · 合并区间', 2), ...])

items 每项为 (标题, 1基页码) 或 (标题, 1基页码, 层级)；层级 >= 1 的条目挂在前一个
层级-1 条目之下作为子标题（默认展开）。

只支持 Chrome headless 产出的经典 xref 结构（无对象流 / 无交叉引用流）。
"""
import re


def _pdf_string(text):
    """CJK 标题用 UTF-16BE + BOM 的 PDF 字面量字符串。"""
    raw = b'\xfe\xff' + text.encode('utf-16-be')
    out = bytearray(b'(')
    for ch in raw:
        if ch in (0x28, 0x29, 0x5C):
            out.append(0x5C)
        out.append(ch)
    out.append(0x29)
    return bytes(out)


def _objects(data):
    """obj 号 -> (偏移, 对象正文 bytes)。"""
    objs = {}
    for m in re.finditer(rb'(\d+)\s+0\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        end = data.index(b'endobj', start)
        objs[num] = (m.start(), data[start:end])
    return objs


def _last_xref(data):
    """返回 (entries, trailer_dict_bytes, xref 偏移)。entries: obj 号 -> 偏移或 None。"""
    i = data.rfind(b'startxref')
    off = int(data[i + 9:data.index(b'%%EOF', i)].strip())
    assert data[off:off + 4] == b'xref', '不是经典 xref 表'
    pos = off + 4
    while data[pos:pos + 1] in (b'\n', b'\r', b' ', b'\t'):
        pos += 1
    entries = {}
    while True:
        nl = data.index(b'\n', pos)
        head = data[pos:nl].split()
        pos = nl + 1
        if head[0] == b'trailer':
            break
        first, count = int(head[0]), int(head[1])
        for j in range(count):
            line = data[pos:pos + 20]
            pos += 20
            if line[17:18] == b'n':
                entries[first + j] = int(line[:10])
            else:
                entries.setdefault(first + j, None)
    t = data.index(b'trailer', off)
    trailer = data[t + 7:data.index(b'startxref', t)]
    return entries, trailer, off


def _page_order(objs, pages_num):
    """递归走页面树，返回按阅读顺序排列的页对象号。"""
    order = []

    def walk(num):
        body = objs[num][1]
        if b'/Type /Pages' in body or b'/Type/Pages' in body:
            kids = re.search(rb'/Kids\s*\[(.*?)\]', body, re.S).group(1)
            for k in re.findall(rb'(\d+)\s+\d+\s+R', kids):
                walk(int(k))
        else:
            order.append(num)

    walk(pages_num)
    return order


def add_bookmarks(path, items):
    """items = [(标题, 1基页码[, 层级]), ...]；原地追加书签后写回 path。"""
    with open(path, 'rb') as f:
        data = f.read()
    objs = _objects(data)
    entries, trailer, prev_off = _last_xref(data)
    root_num = int(re.search(rb'/Root\s+(\d+)\s+\d+\s+R', trailer).group(1))
    info_m = re.search(rb'/Info\s+(\d+)\s+\d+\s+R', trailer)
    pages_num = int(re.search(rb'/Pages\s+(\d+)\s+\d+\s+R', objs[root_num][1]).group(1))
    pages = _page_order(objs, pages_num)
    if len(items) > len(pages):
        raise ValueError('书签数 %d 超过页数 %d' % (len(items), len(pages)))

    norm = [(it[0], it[1], it[2] if len(it) > 2 else 0) for it in items]
    parent_of = [-1] * len(norm)
    children = [[] for _ in norm]
    stack = []
    for i, (_, _, depth) in enumerate(norm):
        if depth > 0:
            if depth > len(stack):
                raise ValueError('第 %d 条书签层级 %d 没有父级' % (i + 1, depth))
            parent_of[i] = stack[depth - 1]
            children[parent_of[i]].append(i)
        del stack[depth:]
        stack.append(i)

    def desc_count(i):
        return sum(1 + desc_count(j) for j in children[i])

    nxt = max(list(objs) + list(e for e in entries if e)) + 1
    out_num = nxt                      # 书签根
    item_nums = [out_num + 1 + i for i in range(len(items))]
    new_root_num = out_num + 1 + len(items)

    new_objs = []
    new_objs.append((out_num, b'<< /Type /Outlines /First %d 0 R /Last %d 0 R /Count %d >>'
                     % (item_nums[0], item_nums[-1], len(items))))
    tops = [i for i, (_, _, d) in enumerate(norm) if d == 0]
    for i, (title, page, _depth) in enumerate(norm):
        sibs = children[parent_of[i]] if parent_of[i] >= 0 else tops
        pos = sibs.index(i)
        parts = [b'/Title ' + _pdf_string(title),
                 b'/Parent %d 0 R' % (item_nums[parent_of[i]] if parent_of[i] >= 0 else out_num),
                 b'/Dest [%d 0 R /Fit]' % pages[page - 1]]
        if pos > 0:
            parts.append(b'/Prev %d 0 R' % item_nums[sibs[pos - 1]])
        if pos < len(sibs) - 1:
            parts.append(b'/Next %d 0 R' % item_nums[sibs[pos + 1]])
        if children[i]:
            parts.append(b'/First %d 0 R /Last %d 0 R /Count %d'
                         % (item_nums[children[i][0]], item_nums[children[i][-1]],
                            desc_count(i)))
        new_objs.append((item_nums[i], b'<< ' + b' '.join(parts) + b' >>'))

    root_body = objs[root_num][1]
    assert b'/Outlines' not in root_body
    inner = root_body.strip()
    assert inner.startswith(b'<<') and inner.endswith(b'>>')
    inner = inner[2:-2] + b' /Outlines %d 0 R ' % out_num
    new_objs.append((new_root_num, b'<<' + inner + b'>>'))

    buf = bytearray(data)
    offsets = {}
    for num, body in new_objs:
        offsets[num] = len(buf)
        buf += b'%d 0 obj\n' % num + body + b'\nendobj\n'

    xref_at = len(buf)
    first = min(offsets)
    count = max(offsets) - first + 1
    buf += b'xref\n%d %d\n' % (first, count)
    for num in range(first, first + count):
        if num in offsets:
            buf += b'%010d 00000 n \n' % offsets[num]
        else:
            buf += b'0000000000 65535 f \n'
    size = max(max(offsets) + 1, int(re.search(rb'/Size\s+(\d+)', trailer).group(1)))
    buf += b'trailer\n<< /Size %d /Root %d 0 R' % (size, new_root_num)
    if info_m:
        buf += b' /Info %s 0 R' % info_m.group(1)
    buf += b' /Prev %d >>\nstartxref\n%d\n%%%%EOF\n' % (prev_off, xref_at)

    with open(path, 'wb') as f:
        f.write(bytes(buf))
    return len(items)


if __name__ == '__main__':
    import sys
    add_bookmarks(sys.argv[1], [('测试书签', 1)])
