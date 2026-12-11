#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""就地修正 OD-题解/*.md 里「可挂靠母题」的措辞。

背景：index.json 给 41 题标了 lc_ref，但 题解/ 的 78 篇里只有 16 题真有对应笔记。
原措辞一律写「你已有的题解笔记」，会引导去点不存在的双链。本脚本按实际存在情况改写，
只替换那一行，不重新生成整篇（避免覆盖 agent 已写好的讲解）。
"""
import glob
import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(BASE, 'OD-题解')
IDX = os.path.join(BASE, 'data', 'od_pack', 'index.json')

OLD_Q = re.compile(r'^> - \*\*可挂靠母题\*\*：.*$', re.M)
OLD_F = re.compile(r'^> - 母题（力扣编号 \d+）：.*$', re.M)


def local_lcs():
    have = set()
    d = os.path.join(BASE, '题解')
    for f in os.listdir(d):
        m = re.match(r'\d+-(\d+)-', f)
        if m:
            have.add(m.group(1))
    return have


def main():
    have = local_lcs()
    index = json.load(open(IDX, encoding='utf-8'))
    by_md = {i['md_name']: i for i in index}
    nq = nf = nskip = 0
    for path in sorted(glob.glob(os.path.join(OUTDIR, '*.md'))):
        name = os.path.basename(path)
        p = by_md.get(name)
        if not p:
            nskip += 1
            continue
        ref = p.get('lc_ref')
        if ref and ref in have:
            q = ('> - **可挂靠母题**：力扣 LC %s ｜ **本地已有笔记**：在 `题解/` 目录里搜 `-%s-` '
                 '就是它，本题只是换了层包装' % (ref, ref))
            f = '> - 母题：[[题解目录]] 里搜 `-%s-`（力扣 LC %s）' % (ref, ref)
        elif ref:
            q = ('> - **可挂靠母题**：思路对应力扣 LC %s ｜ ⚠️ **本地 78 篇笔记里没有这一篇**，'
                 '不要去找双链，只能当力扣题号看' % ref)
            f = '> - 母题：力扣 LC %s（本地暂无笔记）' % ref
        else:
            q = ('> - **可挂靠母题**：无直接对应 —— 属于 OD 特有的「长题面 + 按规则翻译」型，'
                 '考点在读题与模拟')
            f = None

        txt = open(path, encoding='utf-8').read()
        orig = txt
        txt, n1 = OLD_Q.subn(q, txt, count=1)
        nq += n1
        if f:
            if OLD_F.search(txt):
                txt, n2 = OLD_F.subn(f, txt, count=1)
                nf += n2
            elif f.split('：')[0] not in txt:
                txt = txt.replace('> - 本目录总览：[[00-OD题解总览]]',
                                  '> - 本目录总览：[[00-OD题解总览]]\n' + f, 1)
                nf += 1
        if txt != orig:
            open(path, 'w', encoding='utf-8').write(txt)
    print('=> 速览行改写 %d 处；文末关联改写 %d 处；跳过 %d（总览等）' % (nq, nf, nskip))
    print('   本地已有笔记的题号数:', len(have))


if __name__ == '__main__':
    main()
