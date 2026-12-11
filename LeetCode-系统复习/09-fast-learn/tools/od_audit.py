#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""独立审计 OD-题解/：抽出每篇第三节的 Java 代码，真 javac 编译，
再用文档「实测表」里声明的 (输入 → 期望输出) 逐组重跑，核对是否真对得上。

不采信 agent 的自我报告，一切以文件系统为准。

用法：
  python3 tools/od_audit.py              # 审计全部已补全篇
  python3 tools/od_audit.py 47 44        # 只审计指定编号
"""
import json
import os
import re
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = '/tmp/od_audit'

FENCE = re.compile(r'^(`{3,6})(\w*)[ \t]*\n(.*?)\n\1[ \t]*$', re.S | re.M)
AMBIG = re.compile(r'同上|…|\.\.\.|随机|故意|全挤|见下|上限')
SAFE_EXP = re.compile(r'^[-\d.,:;A-Za-z\n ]{1,200}$')
# 期望值允许出现方括号/花括号/百分号（数组输出），单独放宽
SAFE_EXP = re.compile(r'^[-\d.,:;A-Za-z\[\]{}()/%\n ]{1,200}$')


def section_of(txt, head):
    m = re.search(r'^## %s.*?(?=^## |\Z)' % re.escape(head), txt, re.S | re.M)
    return m.group(0) if m else ''


def pick_java_code(sec):
    """取该节第一个「含 class Main」的 java 块；退化到任何含 class Main + Scanner 的块。"""
    blocks = FENCE.findall(sec)
    for _tick, lang, body in blocks:
        if lang == 'java' and 'class Main' in body:
            return body
    for _tick, _lang, body in blocks:
        if 'class Main' in body and 'Scanner' in body:
            return body
    return None


# 文档里表示「换行」的几种写法
NL = re.compile(r'[↵⏎⏎\\n]| / |\s*/\s*')


def cell_to_input(cell):
    """把「输入」单元格还原成 stdin：反引号片段之间视为换行。"""
    parts = re.findall(r'`([^`]*)`', cell)
    if not parts:
        return None
    txt = '\n'.join(parts)
    for token in ('↵', '⏎', '⏎', '\\n'):
        txt = txt.replace(token, '\n')
    # 段间用 " / " 分隔也代表换行（如 `1 2 3` / `123`）
    txt = re.sub(r'\n\s*/\s*\n', '\n', txt)
    return txt


NEG = re.compile(r'而不是|并非|不是|错误|误为')


def cell_to_expect(cell):
    """把「期望」单元格还原成期望输出。

    教训：这类单元格常带批注，如 `1（改成 AAAA，走缝 n）`、`✅ 而不是 0 4:8`。
    若优先抓反引号，会把注释里的对比值当成答案。因此规则改为：
      1. 去掉 ✅❌⚠️ 与粗体星号；
      2. 先看第一个反引号之前是否有裸文本（`1（改成 …）` → 取 `1`）；
      3. 否则取「第一个反引号片段」，且仅当它不含中文括号说明时才用；
      4. 结果必须是短小可打印的期望串，否则放弃该行。
    """
    s = re.sub(r'✅|❌|⚠️|\*\*', '', cell).strip()
    s = re.sub(r'^[『「"\']|[』」"\']$', '', s)
    head = re.split(r'`', s, 1)[0].strip()
    cand = None
    if head and not NEG.search(head):
        cand = head
    else:
        m = re.search(r'`([^`]*)`', s)
        if m and not NEG.search(s) and not re.search(r'[（(].*[)）]', m.group(1)):
            cand = m.group(1).strip()
    if cand is None:
        return None
    for token in ('↵', '⏎', '\\n'):
        cand = cand.replace(token, '\n')
    if len(cand) > 120:
        return None
    return cand


def table_cases(sec):
    """扫描该节所有表格，只认表头同时含「输入」与「期望」的实测表。

    表头与数据行严格同列数后再按下标取列，避免两个老 bug：
      - 把性能基准表 / 讲解对照表误当实测表；
      - 先剥掉编号列再套表头下标，导致整体错位一列（把期望值当输入喂进去）。
    """
    lines = sec.split('\n')
    i = 0
    out = []
    while i < len(lines):
        m = re.match(r'^\|(.+)\|\s*$', lines[i])
        if not m:
            i += 1
            continue
        hdr = [c.strip() for c in m.group(1).split('|')]
        col_in = next((k for k, c in enumerate(hdr) if '输入' in c), None)
        col_exp = next((k for k, c in enumerate(hdr) if '期望' in c), None)
        if col_in is None or col_exp is None:
            i += 1
            continue
        j = i + 1
        while j < len(lines):
            mm = re.match(r'^\|(.+)\|\s*$', lines[j])
            if not mm:
                break
            cells = [c.strip() for c in mm.group(1).split('|')]
            if len(cells) != len(hdr) or re.fullmatch(r'[-: |]+', ''.join(cells)):
                j += 1
                continue
            raw_in = cells[col_in]
            if not AMBIG.search(raw_in.replace('`', '')):
                inp = cell_to_input(raw_in)
                exp = cell_to_expect(cells[col_exp])
                if inp and exp and SAFE_EXP.match(exp.replace('\n', ' ')):
                    out.append((inp if inp.endswith('\n') else inp + '\n', exp))
            j += 1
        i = j
    return out


def canon(s):
    return '\n'.join(' '.join(ln.split())
                     for ln in (s or '').strip().split('\n') if ln.strip())


def doc_state(path):
    """严格判定一篇的完成度，返回 (state, detail)。

    只看 QA:TODO 会漏判：agent 可能只写了第二节，三、四节仍是「待补」。
    """
    txt = open(path, encoding='utf-8').read()
    miss = []
    if 'QA:TODO' in txt:
        return 'todo', '第二节未写'
    if 'status: "已补全"' not in txt:
        miss.append('status 未更新')
    if re.search(r'^待补', txt, re.M) or '待补：' in txt or '待补:' in txt:
        miss.append('三/四节仍是占位')
    if not pick_java_code(section_of(txt, '三、')):
        miss.append('第三节无 class Main 代码')
    sec4 = section_of(txt, '四、')
    if '容易写错' not in sec4:
        miss.append('第四节无易错点表')
    if not miss:
        return 'done', ''
    return 'partial', '；'.join(miss)


def main():
    only = set(sys.argv[1:])
    index = json.load(open(os.path.join(BASE, 'data', 'od_pack', 'index.json'),
                           encoding='utf-8'))
    os.makedirs(WORK, exist_ok=True)
    st = {'checked': 0, 'compile_ok': 0, 'compile_fail': 0, 'no_code': 0,
          'cases': 0, 'case_pass': 0, 'case_fail': 0}
    bad = []
    for p in sorted(index, key=lambda x: x['order']):
        if only and str(p['order']) not in only and p['md_name'][:-3] not in only:
            continue
        path = os.path.join(BASE, 'OD-题解', p['md_name'])
        if not os.path.exists(path):
            continue
        txt = open(path, encoding='utf-8').read()
        if 'QA:TODO' in txt:
            st['checked'] += 1
            st['todo'] = st.get('todo', 0) + 1
            continue
        st['checked'] += 1
        state, detail = doc_state(path)
        if state != 'done':
            st.setdefault(state, 0)
            st[state] += 1
            bad.append((p['order'], p['title'], '%s: %s' % (state, detail)))
            continue
        sec3 = section_of(txt, '三、')
        code = pick_java_code(sec3)
        if not code:
            st['no_code'] += 1
            bad.append((p['order'], p['title'], '第三节没找到 class Main 代码块'))
            continue
        d = os.path.join(WORK, '%02d' % p['order'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'Main.java'), 'w', encoding='utf-8').write(code)
        try:
            c = subprocess.run(['javac', '-encoding', 'UTF-8', 'Main.java'], cwd=d,
                               capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            st['compile_fail'] += 1
            bad.append((p['order'], p['title'], '编译超时'))
            continue
        if c.returncode != 0:
            st['compile_fail'] += 1
            bad.append((p['order'], p['title'], '编译失败: ' + ' | '.join(
                (c.stderr or '').strip().split('\n')[:2])[:160]))
            continue
        st['compile_ok'] += 1
        for feed, exp in table_cases(sec3)[:8]:
            st['cases'] += 1
            tag = feed.strip().replace('\n', ' / ')[:40]
            try:
                r = subprocess.run(['java', 'Main'], cwd=d, input=feed,
                                   capture_output=True, text=True, timeout=25)
            except subprocess.TimeoutExpired:
                st['case_fail'] += 1
                bad.append((p['order'], p['title'], '输入[%s] → 超时' % tag))
                continue
            got = canon(r.stdout)
            if got == canon(exp):
                st['case_pass'] += 1
            else:
                st['case_fail'] += 1
                why = ('运行报错 ' + (r.stderr or '').strip().split('\n')[0][:80]) \
                    if r.returncode else ('期望[%s] 实得[%s]' % (canon(exp)[:40], got[:40]))
                bad.append((p['order'], p['title'], '输入[%s] → %s' % (tag, why)))
    print('==== 审计结果 ====')
    for k in ('checked', 'done', 'partial', 'todo', 'compile_ok', 'compile_fail',
              'no_code', 'cases', 'case_pass', 'case_fail'):
        if k in st:
            print('  %-13s %d' % (k, st[k]))
    print('\n==== 异常 %d 项 ====' % len(bad))
    for o, t, msg in bad:
        print('  %02d %-20s %s' % (o, t[:20], msg))


if __name__ == '__main__':
    main()
