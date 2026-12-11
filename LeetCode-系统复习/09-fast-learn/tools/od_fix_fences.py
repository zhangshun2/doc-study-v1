#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修复 OD-题解/ 里围栏长度不足（两个反引号）的代码块。

od_render.py 早期版本的 fence_len() 有 bug，会把围栏写成 2 个反引号，
Obsidian 不识别为代码块。本脚本只动围栏行，不碰任何正文。
"""
import glob
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(BASE, 'OD-题解')


def fix(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    out = []
    i = 0
    n_fixed = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r'^(`{1,4})(.*)$', ln)
        if m and len(m.group(1)) < 3:
            tick = m.group(1)
            rest = m.group(2)
            # 找到结束围栏（同样长度的反引号行）
            close = None
            for j in range(i + 1, len(lines)):
                if re.match(r'^`{%d}\s*$' % len(tick), lines[j]):
                    close = j
                    break
            if close is not None:
                body = '\n'.join(lines[i + 1:close])
                need = 3
                while '`' * need in body or ('`' * need) == tick + rest[:0]:
                    need += 1
                new = '`' * need + rest
                lines[i] = new
                lines[close] = '`' * need
                n_fixed += 1
        i += 1
    txt = '\n'.join(lines)
    old = open(path, encoding='utf-8').read()
    if txt != old:
        open(path, 'w', encoding='utf-8').write(txt)
    return n_fixed


def main():
    total = 0
    for p in sorted(glob.glob(os.path.join(OUTDIR, '*.md'))):
        n = fix(p)
        if n:
            print('  %-40s 修 %d 处围栏' % (os.path.basename(p), n))
        total += n
    print('=> 共修复 %d 处' % total)


if __name__ == '__main__':
    main()
