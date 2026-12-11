#!/usr/bin/env python3
"""把 sols.json 里的每个版本编译并跑测试用例，全部通过才允许进卡片。"""
import json, os, re, shutil, subprocess, sys

DATA = '/Users/a123456/Desktop/Obsidian/学习文库/LeetCode-系统复习/08-题单热度/data'
WORK = '/tmp/lc/javatest/run'
sols = json.load(open(f'{DATA}/sols.json', encoding='utf-8'))
sigs = json.load(open(f'{DATA}/sigs.json', encoding='utf-8'))
official = json.load(open(f'{DATA}/official46.json', encoding='utf-8'))

def canon_str(want):
    """把 '[[a, b], [c]]' 规范化：内层排序、外层排序。"""
    want = want.strip()
    if want == '[]':
        return '[]'
    assert want.startswith('[['), want
    inner = want[1:-1]
    groups, depth, cur = [], 0, ''
    for ch in inner:
        if ch == '[':
            depth += 1
            if depth == 1:
                cur = ''
                continue
        elif ch == ']':
            depth -= 1
            if depth == 0:
                groups.append(cur)
                continue
        if depth >= 1:
            cur += ch
    out = []
    for g in groups:
        items = [x.strip() for x in g.split(',')] if g.strip() else []
        out.append('[' + ', '.join(sorted(items)) + ']')
    return '[' + ', '.join(sorted(out)) + ']'


only = sys.argv[1:] or sorted(sols)
fail = []
for fid in only:
    s = sols[fid]
    sig = sigs.get(fid, {})
    for ver in ('speed', 'opt'):
        sol = s.get(ver)
        if not sol:
            continue
        shutil.rmtree(WORK, ignore_errors=True)
        os.makedirs(WORK)
        # Solution 类：签名行 + 实现体
        code = sol['code']
        with open(f'{WORK}/Solution.java', 'w', encoding='utf-8') as f:
            f.write('import java.util.*;\n' + code + '\n')
        # 测试类
        lines = ['import java.util.*;',
                 'class TreeNode { int val; TreeNode left, right; TreeNode(int x) { val = x; } }',
                 'class ListNode { int val; ListNode next; ListNode(int x) { val = x; } }',
                 'public class T {',
                 '  static int bad = 0;',
                 '  static TreeNode tree(Integer... vals) {',
                 '    if (vals.length == 0 || vals[0] == null) return null;',
                 '    TreeNode root = new TreeNode(vals[0]);',
                 '    Deque<TreeNode> q = new ArrayDeque<>();',
                 '    q.add(root);',
                 '    int i = 1;',
                 '    while (!q.isEmpty() && i < vals.length) {',
                 '      TreeNode n = q.poll();',
                 '      if (i < vals.length && vals[i] != null) { n.left = new TreeNode(vals[i]); q.add(n.left); }',
                 '      i++;',
                 '      if (i < vals.length && vals[i] != null) { n.right = new TreeNode(vals[i]); q.add(n.right); }',
                 '      i++;',
                 '    }',
                 '    return root;',
                 '  }',
                 '  static ListNode list(int... vals) {',
                 '    ListNode dummy = new ListNode(0), cur = dummy;',
                 '    for (int v : vals) { cur.next = new ListNode(v); cur = cur.next; }',
                 '    return dummy.next;',
                 '  }',
                 '  static String canon(Object o) {',
                 '    List<String> parts = new ArrayList<>();',
                 '    for (Object inner : (List<?>) o) {',
                 '      List<String> ip = new ArrayList<>();',
                 '      if (inner instanceof List) { for (Object x : (List<?>) inner) ip.add(String.valueOf(x)); }',
                 '      else { ip.add(fmt(inner)); }',
                 '      java.util.Collections.sort(ip);',
                 '      parts.add("[" + String.join(", ", ip) + "]");',
                 '    }',
                 '    java.util.Collections.sort(parts);',
                 '    return "[" + String.join(", ", parts) + "]";',
                 '  }',
                 '  static String fmt(Object o) {',
                 '    if (o instanceof TreeNode) {',
                 '      List<String> parts = new ArrayList<>();',
                 '      Queue<TreeNode> q = new LinkedList<>();',
                 '      q.add((TreeNode) o);',
                 '      while (!q.isEmpty()) {',
                 '        TreeNode n = q.poll();',
                 '        if (n == null) { parts.add("null"); continue; }',
                 '        parts.add(String.valueOf(n.val));',
                 '        q.add(n.left);',
                 '        q.add(n.right);',
                 '      }',
                 '      while (!parts.isEmpty() && parts.get(parts.size() - 1).equals("null")) parts.remove(parts.size() - 1);',
                 '      return "[" + String.join(", ", parts) + "]";',
                 '    }',
                 '    if (o instanceof ListNode) {',
                 '      StringBuilder sb = new StringBuilder("[");',
                 '      ListNode h = (ListNode) o;',
                 '      while (h != null) { if (sb.length() > 1) sb.append(", "); sb.append(h.val); h = h.next; }',
                 '      return sb.append("]").toString();',
                 '    }',
                 '    if (o instanceof int[]) return java.util.Arrays.toString((int[]) o);',
                 '    if (o instanceof int[][]) return java.util.Arrays.deepToString((int[][]) o);',
                 '    if (o instanceof Object[]) return java.util.Arrays.deepToString((Object[]) o);',
                 '    return String.valueOf(o);',
                 '  }',
                 '  static void chk(String show, String got, String want) {',
                 '    if (!got.equals(want)) { bad++; System.out.println("FAIL " + show + " got=" + got + " want=" + want); }',
                 '  }',
                 '  public static void main(String[] __argv) {']
        for t in s['tests']:
            use_got = ('canon(' + t['expr'] + ')') if t.get('unordered') else ('fmt(' + t['expr'] + ')')
            use_want = canon_str(t['want']) if t.get('unordered') else t['want']
            if t.get('pre'):
                lines.append('    {')
                for pre in t['pre']:
                    lines.append('      ' + pre)
                lines.append(f'      chk("{t["show"]}", {use_got}, "{use_want}");')
                lines.append('    }')
            else:
                lines.append(f'    chk("{t["show"]}", {use_got}, "{use_want}");')
        lines += ['    System.out.println(bad == 0 ? "ALL PASS" : (bad + " FAILED"));',
                  '    if (bad > 0) System.exit(1);', '  }', '}']
        with open(f'{WORK}/T.java', 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        cp = subprocess.run(['javac', '-encoding', 'UTF-8', 'Solution.java', 'T.java'],
                            cwd=WORK, capture_output=True, text=True)
        if cp.returncode:
            print(f'[{fid}/{ver}] COMPILE ERROR'); print(cp.stderr[:1200]); fail.append((fid, ver)); continue
        rp = subprocess.run(['java', 'T'], cwd=WORK, capture_output=True, text=True, timeout=30)
        out = rp.stdout.strip().splitlines()
        tag = out[-1] if out else rp.stderr[:200]
        print(f'[{fid}/{ver}] {tag}')
        for line in out[:-1]:
            print('    ' + line)
        if rp.returncode or 'ALL PASS' not in rp.stdout:
            fail.append((fid, ver))
print('\n失败:', fail if fail else '无')
sys.exit(1 if fail else 0)
