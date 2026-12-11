#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""题解文档的四套主题 CSS。render_docs.py 按 --theme 注入到每篇题解顶部。

切换：python3 tools/render_docs.py --theme prism|neon|terminal|vapor
"""

# ---------------------------------------------------------------- 1. 黑曜棱镜（默认）
# 对齐 Obsidian Prism 的 obsidian + cobalt + prism：蓝黑底、钴蓝强调、棱镜分光边
PRISM = r"""
/* ===== 黑曜棱镜 Obsidian Prism · obsidian + cobalt + prism ===== */
:root {
  color-scheme: dark;
  --op-bg: #080a0f;
  --op-panel: #0e1118;
  --op-line: #1d2431;
  --op-text: #c3cad6;
  --op-cobalt: #3d7bff;
  --op-cobalt-soft: #6f9dff;
  --op-ice: #7fe4ff;
  --op-iris: #b08bff;
  --op-rose: #ff8ac2;
}
html, body, .markdown-body, .markdown-preview-view, .markdown-source-view,
.markdown-rendered, main, article, section {
  background: var(--op-bg) !important;
  color: var(--op-text) !important;
}
/* 背景：钴蓝顶光 + 棱镜散光 */
body::before {
  content: "";
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(880px 430px at 16% -10%, rgba(61,123,255,.20), transparent 62%),
    radial-gradient(720px 380px at 88% -4%, rgba(176,139,255,.12), transparent 60%),
    radial-gradient(640px 340px at 62% 106%, rgba(127,228,255,.07), transparent 62%);
}
.markdown-rendered { position: relative; z-index: 1; }
/* H1：白字 + 棱镜分光下划线 */
.markdown-rendered h1 {
  color: #f2f6ff !important;
  font-size: 1.92em; letter-spacing: .2px;
  padding-bottom: .5em; border-bottom: none;
  background-image: linear-gradient(90deg,
    var(--op-cobalt) 0%, var(--op-ice) 34%, var(--op-iris) 66%, var(--op-rose) 100%);
  background-repeat: no-repeat;
  background-size: 100% 2px;
  background-position: 0 100%;
  text-shadow: 0 0 22px rgba(61,123,255,.30);
}
/* H2：钴蓝 + 左侧竖条 */
.markdown-rendered h2 {
  color: var(--op-cobalt-soft) !important;
  margin-top: 2.1em; padding-left: .65em;
  border-left: 3px solid var(--op-cobalt);
  border-bottom: none;
  text-shadow: 0 0 16px rgba(61,123,255,.28);
}
.markdown-rendered h3 {
  color: var(--op-ice) !important; margin-top: 1.55em;
}
.markdown-rendered h3::before { content: "◈ "; color: var(--op-cobalt); opacity: .85; }
.markdown-rendered h4 { color: var(--op-iris) !important; }
.markdown-rendered strong { color: #ffffff !important; }
.markdown-rendered a {
  color: var(--op-cobalt-soft) !important;
  text-decoration: none;
  border-bottom: 1px solid rgba(61,123,255,.42);
}
.markdown-rendered a:hover { text-shadow: 0 0 10px rgba(111,157,255,.65); }
/* 行内代码 */
.markdown-rendered code {
  background: #101725 !important;
  color: var(--op-ice) !important;
  border: 1px solid #1b2942;
  border-radius: 4px;
  padding: .1em .38em;
  font-size: .92em;
}
/* 代码块：黑曜玻璃 + 钴蓝左边条 + 顶部棱镜细线 */
.markdown-rendered pre {
  position: relative;
  background: linear-gradient(180deg, #0d1219, #090c12) !important;
  border: 1px solid #1a2230;
  border-left: 3px solid var(--op-cobalt);
  border-radius: 8px;
  padding: 15px 17px;
  box-shadow: 0 10px 30px rgba(0,0,0,.55), inset 0 1px 0 rgba(255,255,255,.04);
}
.markdown-rendered pre::before {
  content: "";
  position: absolute; left: 0; right: 0; top: 0; height: 1px;
  border-radius: 8px 8px 0 0;
  background: linear-gradient(90deg,
    rgba(61,123,255,.85), rgba(127,228,255,.55) 40%,
    rgba(176,139,255,.45) 72%, rgba(255,138,194,.30));
}
.markdown-rendered pre code {
  background: transparent !important; border: none;
  color: #bfd4f2 !important;
  font-size: 13px; line-height: 1.78;
}
/* 引用块 */
.markdown-rendered blockquote {
  background: linear-gradient(180deg, rgba(61,123,255,.08), rgba(14,17,24,.72));
  border: 1px solid rgba(61,123,255,.22);
  border-left: 3px solid var(--op-cobalt);
  border-radius: 8px;
  color: #b9c6dc;
  margin-left: 0; padding: .8em 1.05em;
  box-shadow: 0 6px 22px rgba(0,0,0,.30);
}
.markdown-rendered blockquote p { margin: .3em 0; }
/* 表格 */
.markdown-rendered table {
  border-collapse: separate; border-spacing: 0; width: 100%;
  font-size: .94em;
  border: 1px solid var(--op-line);
  border-radius: 8px; overflow: hidden;
}
.markdown-rendered th {
  background: linear-gradient(180deg, #16223a, #0f1726) !important;
  color: #dbe7ff !important;
  letter-spacing: .35px;
  border: none !important;
  border-bottom: 1px solid #24334d !important;
  padding: 9px 11px;
}
.markdown-rendered td {
  border: none !important;
  border-bottom: 1px solid rgba(29,36,49,.85) !important;
  padding: 8px 11px;
  color: #b6c1d1;
}
.markdown-rendered tbody tr:nth-child(even) td { background: #0b0e15 !important; }
.markdown-rendered tbody tr:hover td { background: #101724 !important; }
.markdown-rendered tbody tr:last-child td { border-bottom: none !important; }
.markdown-rendered hr {
  border: none; height: 1px;
  background: linear-gradient(90deg, rgba(61,123,255,.55), rgba(29,36,49,.9) 60%, transparent);
}
.markdown-rendered mark { background: rgba(61,123,255,.30) !important; color: #fff !important; }
/* 打印 / PDF */
@media print {
  @page { margin: 14mm 12mm; }
  html, body, .markdown-preview-view, .markdown-rendered {
    background: #080a0f !important; color: var(--op-text) !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  body::before { display: none; }
  .markdown-rendered pre { box-shadow: none; }
  .markdown-rendered pre code { font-size: 10.5px; }
  .markdown-rendered table { font-size: 10.2px; }
  .markdown-rendered tr { page-break-inside: avoid; }
  .markdown-rendered thead { display: table-header-group; }
  .markdown-rendered h2, .markdown-rendered h3 { page-break-after: avoid; }
}
"""
# ---------------------------------------------------------------- 2. 霓虹矩阵
NEON = r"""
/* ===== 霓虹矩阵 Neon Matrix ===== */
:root {
  color-scheme: dark;
  --nm-bg: #05060a; --nm-line: #1b2432; --nm-text: #c9d6e4;
  --nm-cyan: #22e6d0; --nm-magenta: #ff2d9b; --nm-violet: #8a6bff;
}
html, body, .markdown-body, .markdown-preview-view, .markdown-source-view,
.markdown-rendered, main, article, section {
  background: var(--nm-bg) !important; color: var(--nm-text) !important;
}
body::before {
  content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background-image:
    radial-gradient(900px 420px at 18% -8%, rgba(34,230,208,.14), transparent 62%),
    radial-gradient(760px 380px at 92% 4%, rgba(255,45,155,.10), transparent 60%),
    linear-gradient(rgba(27,36,50,.55) 1px, transparent 1px),
    linear-gradient(90deg, rgba(27,36,50,.55) 1px, transparent 1px);
  background-size: auto, auto, 32px 32px, 32px 32px;
}
.markdown-rendered { position: relative; z-index: 1; }
.markdown-rendered h1 {
  color: #eafcff !important; font-size: 1.9em;
  border-bottom: 1px solid var(--nm-line); padding-bottom: .45em;
  text-shadow: 0 0 18px rgba(34,230,208,.45), 0 0 42px rgba(34,230,208,.18);
}
.markdown-rendered h2 {
  color: var(--nm-cyan) !important; margin-top: 2em; padding-left: .6em;
  border-left: 3px solid var(--nm-cyan); border-bottom: none;
  text-shadow: 0 0 14px rgba(34,230,208,.35);
}
.markdown-rendered h3 { color: var(--nm-magenta) !important; margin-top: 1.5em;
  text-shadow: 0 0 12px rgba(255,45,155,.30); }
.markdown-rendered h4 { color: var(--nm-violet) !important; }
.markdown-rendered strong { color: #fff !important; }
.markdown-rendered a { color: var(--nm-cyan) !important; text-decoration: none;
  border-bottom: 1px dashed rgba(34,230,208,.45); }
.markdown-rendered code {
  background: #0e1622 !important; color: #7ef9e8 !important;
  border: 1px solid #17303a; border-radius: 3px; padding: .1em .38em;
}
.markdown-rendered pre {
  background: #060a11 !important; border: 1px solid #16222f;
  border-left: 3px solid var(--nm-cyan); border-radius: 4px; padding: 14px 16px;
  box-shadow: 0 0 0 1px rgba(34,230,208,.06), 0 8px 26px rgba(0,0,0,.55);
}
.markdown-rendered pre code {
  background: transparent !important; border: none;
  color: #b9e8ef !important; font-size: 13px; line-height: 1.75;
}
.markdown-rendered blockquote {
  background: linear-gradient(180deg, rgba(34,230,208,.05), rgba(10,14,23,.6));
  border: 1px solid rgba(34,230,208,.20); border-left: 3px solid var(--nm-cyan);
  border-radius: 4px; color: #b6c8d8; margin-left: 0; padding: .7em 1em;
}
.markdown-rendered table { border-collapse: collapse; width: 100%; font-size: .94em; }
.markdown-rendered th {
  background: linear-gradient(180deg, #10202b, #0a1119) !important;
  color: var(--nm-cyan) !important; border: 1px solid #1d3040 !important; padding: 8px 10px;
}
.markdown-rendered td { border: 1px solid #16222f !important; padding: 7px 10px; color: #b9c8d6; }
.markdown-rendered tbody tr:nth-child(even) td { background: #070b12 !important; }
.markdown-rendered hr { border: none; border-top: 1px solid var(--nm-line); }
.markdown-rendered mark { background: rgba(255,45,155,.28) !important; color: #fff !important; }
@media print {
  @page { margin: 14mm 12mm; }
  html, body, .markdown-preview-view, .markdown-rendered {
    background: #05060a !important; color: var(--nm-text) !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  body::before { display: none; }
  .markdown-rendered table { font-size: 10.5px; }
  .markdown-rendered tr { page-break-inside: avoid; }
}
"""

# ---------------------------------------------------------------- 3. 赛博终端
TERMINAL = r"""
/* ===== 赛博终端 Cyberdeck Terminal ===== */
:root {
  color-scheme: dark;
  --ct-bg: #030805; --ct-green: #39ff88; --ct-green-dim: #1f9a52;
  --ct-amber: #ffd24a; --ct-text: #b8f5cf;
}
html, body, .markdown-body, .markdown-preview-view, .markdown-source-view,
.markdown-rendered, main, article, section {
  background: var(--ct-bg) !important; color: var(--ct-text) !important;
  font-family: "SFMono-Regular", "JetBrains Mono", Menlo, Consolas, monospace !important;
}
body::after {
  content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 2;
  background: repeating-linear-gradient(0deg, rgba(0,0,0,0) 0px, rgba(0,0,0,0) 2px,
    rgba(0,0,0,.30) 3px, rgba(0,0,0,0) 4px);
  opacity: .45;
}
.markdown-rendered { position: relative; z-index: 1; }
.markdown-rendered h1 {
  color: var(--ct-green) !important; font-size: 1.85em;
  border-bottom: 1px dashed rgba(57,255,136,.35); padding-bottom: .4em;
  text-shadow: 0 0 16px rgba(57,255,136,.55);
}
.markdown-rendered h2 { color: var(--ct-green) !important; margin-top: 2em;
  text-shadow: 0 0 12px rgba(57,255,136,.35); }
.markdown-rendered h2::before { content: ">> "; color: var(--ct-green-dim); }
.markdown-rendered h3 { color: var(--ct-amber) !important;
  text-shadow: 0 0 10px rgba(255,210,74,.30); }
.markdown-rendered h3::before { content: "· "; color: var(--ct-green-dim); }
.markdown-rendered strong { color: #eaffef !important; }
.markdown-rendered a { color: var(--ct-amber) !important; text-decoration: none; }
.markdown-rendered code {
  background: #061a0f !important; color: #7dffb0 !important;
  border: 1px solid #133a22; border-radius: 2px; padding: .08em .34em;
}
.markdown-rendered pre {
  background: #04120a !important; border: 1px solid #14361f;
  border-left: 3px solid var(--ct-green); border-radius: 3px; padding: 14px 16px;
  box-shadow: inset 0 0 40px rgba(57,255,136,.045);
}
.markdown-rendered pre code {
  background: transparent !important; border: none;
  color: #a9ffc8 !important; font-size: 12.8px; line-height: 1.8;
}
.markdown-rendered blockquote {
  background: rgba(57,255,136,.04); border: 1px solid rgba(57,255,136,.18);
  border-left: 3px solid var(--ct-green-dim); color: #97dfb4; margin-left: 0; padding: .65em 1em;
}
.markdown-rendered table { border-collapse: collapse; width: 100%; font-size: .93em; }
.markdown-rendered th { background: #06180d !important; color: var(--ct-green) !important;
  border: 1px solid #17402a !important; padding: 7px 9px; }
.markdown-rendered td { border: 1px solid #12301f !important; padding: 6px 9px; color: #a6dcbc; }
.markdown-rendered tbody tr:nth-child(even) td { background: #04100a !important; }
.markdown-rendered hr { border: none; border-top: 1px dashed rgba(57,255,136,.25); }
@media print {
  @page { margin: 14mm 12mm; }
  html, body, .markdown-preview-view, .markdown-rendered {
    background: #030805 !important; color: var(--ct-text) !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  body::after { display: none; }
  .markdown-rendered pre code { font-size: 10.5px; }
}
"""

# ---------------------------------------------------------------- 4. 全息紫调
VAPOR = r"""
/* ===== 全息紫调 Hologram Violet ===== */
:root {
  color-scheme: dark;
  --hv-bg: #0a0714; --hv-line: #2a1f47; --hv-text: #d9d2ee;
  --hv-cyan: #5ef2ff; --hv-pink: #ff6ad5; --hv-violet: #a97bff;
}
html, body, .markdown-body, .markdown-preview-view, .markdown-source-view,
.markdown-rendered, main, article, section {
  background: var(--hv-bg) !important; color: var(--hv-text) !important;
}
body::before {
  content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(820px 460px at 12% -6%, rgba(94,242,255,.16), transparent 60%),
    radial-gradient(900px 520px at 88% 8%, rgba(255,106,213,.16), transparent 62%),
    radial-gradient(700px 420px at 50% 108%, rgba(169,123,255,.14), transparent 60%);
}
.markdown-rendered { position: relative; z-index: 1; }
.markdown-rendered h1 {
  font-size: 1.9em;
  background: linear-gradient(92deg, var(--hv-cyan), var(--hv-violet) 52%, var(--hv-pink));
  -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
  border-bottom: 1px solid var(--hv-line); padding-bottom: .42em;
}
.markdown-rendered h2 {
  color: var(--hv-cyan) !important; margin-top: 2em;
  border-bottom: 1px solid var(--hv-line); padding-bottom: .28em;
  text-shadow: 0 0 16px rgba(94,242,255,.28);
}
.markdown-rendered h3 { color: var(--hv-pink) !important; margin-top: 1.5em; }
.markdown-rendered h4 { color: var(--hv-violet) !important; }
.markdown-rendered strong { color: #fff !important; }
.markdown-rendered a { color: var(--hv-cyan) !important; text-decoration: none; }
.markdown-rendered code {
  background: #1a1130 !important; color: #b6f7ff !important;
  border: 1px solid #2f2153; border-radius: 4px; padding: .1em .38em;
}
.markdown-rendered pre {
  background: linear-gradient(180deg, rgba(28,18,50,.92), rgba(14,9,26,.96)) !important;
  border: 1px solid #2f2153; border-radius: 10px; padding: 16px 18px;
  box-shadow: 0 10px 34px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.05);
}
.markdown-rendered pre code {
  background: transparent !important; border: none;
  color: #cfd6ff !important; font-size: 13px; line-height: 1.8;
}
.markdown-rendered blockquote {
  background: linear-gradient(180deg, rgba(169,123,255,.10), rgba(18,12,34,.65));
  border: 1px solid rgba(169,123,255,.28); border-left: 3px solid var(--hv-violet);
  border-radius: 8px; color: #cfc6e8; margin-left: 0; padding: .75em 1.05em;
  box-shadow: 0 4px 18px rgba(0,0,0,.28);
}
.markdown-rendered table {
  border-collapse: separate; border-spacing: 0; width: 100%; font-size: .94em;
  border: 1px solid var(--hv-line); border-radius: 8px; overflow: hidden;
}
.markdown-rendered th {
  background: linear-gradient(180deg, #221640, #180f2e) !important;
  color: #e6dcff !important; border: none !important;
  border-bottom: 1px solid var(--hv-line) !important; padding: 9px 11px;
}
.markdown-rendered td {
  border: none !important; border-bottom: 1px solid rgba(42,31,71,.7) !important;
  padding: 8px 11px; color: #c9c0e0;
}
.markdown-rendered tbody tr:nth-child(even) td { background: rgba(24,15,46,.55) !important; }
.markdown-rendered hr { border: none; border-top: 1px solid var(--hv-line); }
@media print {
  @page { margin: 14mm 12mm; }
  html, body, .markdown-preview-view, .markdown-rendered {
    background: #0a0714 !important; color: var(--hv-text) !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  body::before { display: none; }
  .markdown-rendered h1 { -webkit-text-fill-color: #5ef2ff; }
}
"""

THEMES = {
    'prism': ('黑曜棱镜 Obsidian Prism', PRISM),
    'neon': ('霓虹矩阵 Neon Matrix', NEON),
    'terminal': ('赛博终端 Cyberdeck', TERMINAL),
    'vapor': ('全息紫调 Hologram Violet', VAPOR),
}


def get(name):
    return THEMES.get(name, THEMES['prism'])[1].strip()
