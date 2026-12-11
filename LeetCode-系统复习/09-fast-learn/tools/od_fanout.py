#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OD-题解/ 白话自问自答 fan-out 的任务清单与写作规范。

实际编排由 run_workflow 完成，本文件只提供 STYLE（注入给每个 agent 的写作规范）
与 tasks()/prompt_for()（挑出仍需补全的题、生成任务提示）。
风格对齐「题解/01-3-无重复字符的最长子串.md」里那段问答式白话精讲。
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(BASE, 'data', 'od_pack', 'index.json')
OUTDIR = os.path.join(BASE, 'OD-题解')
IMGDIR = os.path.join(BASE, 'data', 'od_pack', 'images')
SCRATCH = os.path.join(os.path.expanduser('~'), '.gemini', 'antigravity', 'brain',
                       '4b658fb4-c4a1-4c6f-aa56-bff3da61348a', 'scratch', 'od_jobs')

STYLE = """================ 写作风格（必须严格照做） =================
读者是「看得懂 Java 但算法不熟」的人。全中文，口语化，像在工位旁边给他讲题。

硬性要求：
1. 「二、白话自问自答」必须是**自问自答**。用 `> [!question] 问：……` 起头，紧跟回答。
   问题要是一个真外行会问出口的话，不要「算法思路是什么」这种空话。
   建议的问题序列（按题目增删，一般 5~7 问）：
     ① 这题到底让我干什么？（拆掉花哨包装，用人话复述题面）
     ② 最笨的办法是什么？为什么不行？（朴素解 + 算清慢在哪 / 错在哪）
     ③ 关键的那一步是怎么想到的？（这题的"啊原来如此"点，单独一问，全篇重心）
     ④ 能不能带我走一遍例子？（**必须**用题目自己的样例，逐轮列表格）
     ⑤ 哪里最容易写错？（必须给「容易写错 / 正确写法 / 为什么会错」三列对照表）
     ⑥ 一句话怎么记住？
2. **先建画面，再上代码**。用一个具体比喻把问题立起来（参考：滑动窗口那篇用的是
   「走廊 + 玻璃框 + 小本子」）。比喻要能撑起后面的推理，不是装饰。
3. 多用表格和 ASCII 图，ASCII 图用 ```text 围栏。例如：
       a   b   c   a
       ┌───┬───┬───┐
       │ a │ b │ c │   ← 框住的才是"窗口"
       └───┴───┴───┘
4. 逐轮执行表是灵魂。列要有：轮次 / 这一步读到什么 / 状态怎么变 / 答案怎么更新。
5. 讲「为什么」不讲「是什么」。每处关键写法都要能回答「不这样写会怎样」。
6. 关键结论加粗。易错用 > [!WARNING] 或 > [!CAUTION]；顿悟用 > [!TIP]；
   背景补充用 > [!NOTE]。这四种 callout 是本库通用格式。
7. 禁止：空洞总结、"综上所述"、抄题目原文当解释、堆术语不解释、
   用「易知」「显然」「不难发现」。
8. 正文不用 emoji 装饰（表格里的 ✅❌ 可以）。
9. 篇幅：讲透为止，一般 120~220 行。宁可长，不可空。

================ OCR 脏数据的处理 =================
第一节是机器从截图识别的，**照录不动**，错字很多：
  「电着」=电箱、「1」/「l」/「I」互串、「O」/「0」互串、
  全角标点混进代码、行号残留、「用例」小节的输入/输出标签粘连错位、
  中文同音错字（「人量」=大量、「天热」=天然、「成入」=放入）。

你的职责是**在第二节把它讲对**：
- 在「① 这题到底让我干什么」里先把真实题意说清楚，该纠正的纠正。
- 明确点出 OCR 错了哪里，写法：`（注：OCR 原文作「X」，实际应为「Y」）`
- 「用例」粘连时，自己从混乱文本里把 输入/输出/说明 重新对齐，
  在第二节用干净的表格重写一遍样例。
- 如果读 OCR 文本无法确定题意（尤其「输入描述」只剩「元」「无」「—」这类单字），
  **必须重新识别原图再写，不要猜**。
  ⚠️ 重要：`read_file` 读 jpg/png 只会返回「Showing binary file」**占位，看不见图**。
  唯一可靠的看图方式是再用一次 Vision OCR（本机已编好现成工具，直接用）：
      SCRATCH/ocr/ocr "IMGDIR/题名.jpg"
  它会按纵向切块识别并输出带顺序的文本，比首轮结果更完整；
  想要局部更清晰，先切块再识别：
      sips -c 1400 1257 --cropOffset <y> 0 "原图.jpg" --out SCRATCH/tile.png
      SCRATCH/ocr/ocr SCRATCH/tile.png
  原图目录：IMGDIR
========================================================"""


def tasks(limit=None, only=None, include_done=False):
    index = json.load(open(IDX, encoding='utf-8'))
    out = []
    for p in index:
        if only and only not in (p['title'], p['slug'], p['file'], str(p['order']),
                                 p['md_name']):
            continue
        path = os.path.join(OUTDIR, p['md_name'])
        if not os.path.exists(path):
            continue
        if not include_done and '<!-- QA:TODO -->' not in open(path, encoding='utf-8').read():
            continue
        out.append((p, path))
        if limit and len(out) >= limit:
            break
    return out


def prompt_for(p, path):
    ref = ('力扣 LC %s（题解/ 目录里有同名母题笔记，可对照讲"换了什么皮"）'
           % p['lc_ref']) if p.get('lc_ref') else '无直接对应，重点讲"读长题面 → 翻译成代码"'
    style = STYLE.replace('SCRATCH', SCRATCH).replace('IMGDIR', IMGDIR)
    return """你在为「华为 OD 机试题库」写一份**小白能看懂**的题解。目标文件已存在，含 OCR 原文骨架。

目标文件：%s

题目：%s ｜ 考点：%s ｜ 内核：%s ｜ 可挂靠母题：%s

只改这一个文件，不要动其他任何文件。分三步：

【第 1 步】读文件吃透题面。若「输入描述」只剩「元」「无」「—」这类单字，或题意不明，
必须按下面规范里的方法看原图，不要猜。

【第 2 步】把文件里的 `<!-- QA:TODO -->` 整行替换成「白话自问自答」正文，严格遵守风格规范。
（Obsidian 的 callout 语法：`> [!question] 标题` 后面每行以 `> ` 开头。）

【第 3 步】替换「三、考场版」和「四、易错点与自测」两节的"待补"占位文字：
- 第三节：一份**完整可直接提交**的 Java ACM 版（`public class Main` + `main` 里读 stdin
  + `System.out` 输出答案 + 算法方法体），中文注释标出「读入形态」和「输出格式」。
  **必须真实验证**：写到 %s/%s/Main.java，`javac Main.java`，
  再用 `printf '样例输入\\n' | java Main` 跑一遍，确认输出与题面样例一致；不对就改到对。
  （文件名必须叫 Main.java，否则 javac 报错）
  文档里贴验证过的代码，代码块后补一句「已实测：输入 … → 输出 …」。
  若题面里空格是有效数据，要说明为什么不能用 sc.next()。
- 第四节：一张 3~5 行的「易错点」表（列：容易写错 / 正确写法 / 为什么会错）
  + 2~4 条闭卷自测问题（检验是否真懂，别出默写代码那种）。
- 最后把 frontmatter 的 `status: "待补白话讲解"` 改成 `status: "已补全"`。

风格规范（照做）：
%s

完成后回一句话报告：题名 / 是否看了原图 / javac 是否通过 / 实测了哪几组输入 / 新增正文行数。
""" % (path, p['title'], p['topic'], p.get('essence') or '—', ref,
       SCRATCH, p['order'], style)


if __name__ == '__main__':
    os.makedirs(SCRATCH, exist_ok=True)
    ts = tasks()
    print('待处理 %d 篇' % len(ts))
    for p, _ in ts[:12]:
        print('  ', p['md_name'], '(%s)' % p['topic'])
