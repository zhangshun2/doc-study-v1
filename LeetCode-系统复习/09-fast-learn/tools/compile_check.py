#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""编译校验：把每份草稿里的 Java 代码单独编译（JDK 8），报告失败项与首条错误。

用法：
  python3 tools/compile_check.py            # 校验全部草稿
  python3 tools/compile_check.py --only 3
  python3 tools/compile_check.py --show      # 额外打印失败代码片段
"""
import json
import os
import re
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
DRAFTS = os.path.join(DATA, 'drafts')
BUILD = os.path.join(DATA, 'build')

HELPERS = {
    'ListNode': '''public class ListNode {
    public int val;
    public ListNode next;

    public ListNode() {
    }

    public ListNode(int val) {
        this.val = val;
    }

    public ListNode(int val, ListNode next) {
        this.val = val;
        this.next = next;
    }
}
''',
    'TreeNode': '''public class TreeNode {
    public int val;
    public TreeNode left;
    public TreeNode right;

    public TreeNode() {
    }

    public TreeNode(int val) {
        this.val = val;
    }

    public TreeNode(int val, TreeNode left, TreeNode right) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}
''',
}

CLASS_RE = re.compile(r'(?:^|\n)\s*(?:public\s+)?(?:final\s+)?class\s+(\w+)')


def compile_one(slug, code):
    d = os.path.join(BUILD, slug)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)

    m = CLASS_RE.search(code)
    cls = m.group(1) if m else 'Solution'
    files = [os.path.join(d, cls + '.java')]
    open(files[0], 'w', encoding='utf-8').write(code)

    for name, src in HELPERS.items():
        if re.search(r'\b%s\b' % name, code) and name != cls:
            fp = os.path.join(d, name + '.java')
            open(fp, 'w', encoding='utf-8').write(src)
            files.append(fp)

    r = subprocess.run(['javac', '-encoding', 'UTF-8'] + files,
                       capture_output=True, text=True, cwd=d)
    return r.returncode == 0, (r.stderr or r.stdout).strip(), cls


def main():
    problems = json.load(open(os.path.join(DATA, 'problems.json'), encoding='utf-8'))
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    show = '--show' in sys.argv
    os.makedirs(BUILD, exist_ok=True)

    ok, fail, nodraft = [], [], []
    for p in problems:
        if only and only not in (p['slug'], p['num']):
            continue
        dp = os.path.join(DRAFTS, p['slug'] + '.json')
        if not os.path.exists(dp):
            nodraft.append(p)
            continue
        d = json.load(open(dp, encoding='utf-8'))
        code = (d.get('java') or '').strip()
        if not code:
            fail.append((p, 'empty java field', ''))
            continue
        good, msg, cls = compile_one(p['slug'], code)
        if good:
            ok.append(p)
        else:
            fail.append((p, msg, code))

    print('compile OK : %d' % len(ok))
    print('compile FAIL: %d' % len(fail))
    print('no draft   : %d' % len(nodraft))

    for p, msg, code in fail:
        first = [l for l in msg.splitlines() if 'error' in l.lower()][:2]
        print('\n--- %s %s (%s)' % (p['num'], p['cn'], p['slug']))
        for l in (first or msg.splitlines()[:3]):
            print('    ' + l)
        if show and code:
            print(code)

    if nodraft:
        print('\nmissing drafts:')
        for p in nodraft:
            print('   ', p['num'], p['cn'])
    return 0 if not fail else 1


if __name__ == '__main__':
    sys.exit(main())