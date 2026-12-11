#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 预览-主题.html：四套主题并排预览（iframe 隔离 CSS）。

用法：python3 tools/preview_themes.py
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, '预览-主题.html')

SAMPLE = """
<h1>1 · 3. 无重复字符的最长子串 / Longest Substring</h1>
<blockquote><p><strong>30 秒速览：</strong>记忆钩子「右扩左跳，长度随记」；主解法「滑动窗口」；时间 <strong>O(n)</strong>，空间 <strong>O(1)</strong>。</p></blockquote>
<h2>题干</h2>
<p>给定一个字符串 <code>s</code>，请你找出其中不含有重复字符的 <strong>最长子串</strong> 的长度。</p>
<h3>示例</h3>
<pre><code>输入：s = "abcabcbb"
输出：3
解释：最长无重复子串是 "abc"，长度 3。</code></pre>
<h2>答案</h2>
<pre><code>class Solution {
    public int lengthOfLongestSubstring(String s) {
        // lastIndex[c] 记录字符 c 上一次出现的下标，-1 表示还没出现过
        int[] lastIndex = new int[128];
        Arrays.fill(lastIndex, -1);

        int windowStart = 0;   // 当前窗口的左边界
        int maxLength = 0;     // 历史最长无重复子串长度

        for (int right = 0; right &lt; s.length(); right++) {
            char currentChar = s.charAt(right);
            if (lastIndex[currentChar] &gt;= windowStart) {
                windowStart = lastIndex[currentChar] + 1;
            }
            lastIndex[currentChar] = right;
            maxLength = Math.max(maxLength, right - windowStart + 1);
        }
        return maxLength;
    }
}</code></pre>
<h2>数据量与算法分析</h2>
<h3>1. 数据范围决定了什么</h3>
<p>n ≤ 5×10<sup>4</sup>：<code>O(n^2)</code> 约 2.5×10<sup>9</sup> 次操作，Java 会超时；<code>O(n)</code> 安全。</p>
<h3>3. 关键决策点</h3>
<table>
<thead><tr><th>决策点</th><th>选择</th><th>理由</th></tr></thead>
<tbody>
<tr><td>用什么记录上次位置</td><td>int[128] 定长数组</td><td>字符集固定，数组下标即字符</td></tr>
<tr><td>left 怎么移动</td><td>只在窗口内重复时跳</td><td>只跳不退，保证 O(n)</td></tr>
<tr><td>答案何时更新</td><td>每轮末尾</td><td>窗口始终合法</td></tr>
</tbody>
</table>
<h3>5. 易错点</h3>
<ul>
<li>无条件执行 <code>left = last[c] + 1</code> → <code>abba</code> 会把左边界拉回去</li>
<li>初始化 <code>last</code> 为 0 → 首个字符就误判重复</li>
</ul>
"""

PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>主题预览 · LeetCode 题解</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: #0b0b10; color: #d7d7e0;
         font-family: -apple-system, "PingFang SC", sans-serif; }}
  header {{ padding: 22px 28px 10px; }}
  header h1 {{ margin: 0 0 6px; font-size: 19px; color: #fff; }}
  header p {{ margin: 0; font-size: 13px; color: #8a8a9a; }}
  .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; padding: 16px 22px 30px; }}
  .card {{ background: #12121a; border: 1px solid #232330; border-radius: 12px; overflow: hidden; }}
  .card h2 {{ margin: 0; padding: 12px 14px; font-size: 13px; color: #fff;
              border-bottom: 1px solid #232330; display: flex; justify-content: space-between; }}
  .card h2 span {{ font-size: 11px; color: #7d7d90; font-weight: 400; }}
  iframe {{ width: 100%; height: 720px; border: 0; background: #080a0f; }}
  footer {{ padding: 0 28px 28px; font-size: 12px; color: #6f6f80; line-height: 1.9; }}
  code {{ background: #1b1b26; padding: 1px 5px; border-radius: 3px; color: #b9b9cc; }}
</style>
</head>
<body>
<header>
  <h1>四套主题并排对比</h1>
  <p>当前已应用到全部 78 篇：<strong style="color:#6f9dff">黑曜棱镜（obsidian + cobalt + prism）</strong></p>
</header>
<div class="grid">
{cards}
</div>
<footer>
  切换命令：<code>python3 tools/render_docs.py --theme prism</code> /
  <code>--theme neon</code> / <code>--theme terminal</code> / <code>--theme vapor</code>
</footer>
</body>
</html>
"""


def build():
    cards = []
    for key in ('prism', 'neon', 'terminal', 'vapor'):
        name, css = themes.THEMES[key]
        doc = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
               '<style>%s</style></head><body>'
               '<div class="markdown-preview-view markdown-rendered">%s</div>'
               '</body></html>' % (css, SAMPLE))
        cards.append('<div class="card"><h2>%s <span>%s</span></h2>'
                     '<iframe srcdoc="%s"></iframe></div>'
                     % (html.escape(name), key, html.escape(doc, quote=True)))
    open(OUT, 'w', encoding='utf-8').write(PAGE.format(cards='\n'.join(cards)))
    print('wrote', OUT)


if __name__ == '__main__':
    build()