# 09-fast-learn · 快速理解 / 快速记忆题单

> 目标只有一个：**考场能闭卷默写**。
> 所以每篇题解都按「30 秒速览 → 题干 → 答案 → 数据量与算法分析 → 记忆与自测」固定五段排版，
> 位置本身就是记忆线索。

## 从哪开始

1. 打开 [[05-总题单]]，按序号从上往下刷——序号就是优先级（华为考频 → 小米考频 → OD 覆盖）。
2. 每题的「本地笔记」列已经链到对应题解。
3. 复习时只看题解顶部的 **30 秒速览**：先回忆「记忆钩子」，想不起来再往下翻代码。
4. 只看 [[00-题解总览]] 也能一屏扫完所有题的钩子，用来做每日抽查。

## 目录结构

```text
09-fast-learn/
├── 00-题解总览.md          全部题解的钩子速查表（自动生成）
├── 05-总题单.md            ★ 唯一刷题清单，78 题，按热度排序
├── 01~04 四份原始题单      原料/背景，不再用作选题入口
├── 题解/                  78 篇，一题一文档（render_docs.py 自动生成）
├── OD-模板/               ★ 手写，非自动生成：ACM 输入输出通用模板与三大坑
├── OD-题解/               63 篇 OD 真题包装（来自同事给的 2023-08 截图包，OCR 后入库）
├── tools/                 生成与校验脚本
└── data/                  题面数据、草稿、参考实现
```

> `OD-模板/` 是人工维护的，不参与 `tools/render_docs.py` 的渲染，也不会被下次生成覆盖。

## 每篇题解的固定结构

| 段 | 作用 | 怎么用 |
|---|---|---|
| 30 秒速览 | 记忆钩子 + 主解法 + 复杂度 | 复习第一眼只看这里 |
| 一句话思路 | 说破题点 | 用来判断「我是不是真懂了」 |
| 识别信号 | 看到什么特征选它 | 考场读题时对号入座 |
| 题干 | 官方题面 + 示例 + 约束 | 不看原站也能做题 |
| 答案 | 平铺 Java，带中文注释 | 逐行念一遍，就是默写稿 |
| OD · ACM 版本 | 同一算法的 `class Main` + stdin/stdout 版 | 考 OD 前照抄；壳见 [[01-ACM输入输出通用模板]] |
| 代码执行流程 | 用大白话把代码走一遍 | 卡住时对照 |
| 数据量与算法分析 | 范围 → 预算 → 演进 → 决策 → 易错 | 理解的主战场 |
| 记忆与自测 | 闭卷自测题 + 变形 | 检验是否真的记住 |

## 主题

每篇题解顶部内嵌 `<style>`，默认 **黑曜棱镜（obsidian + cobalt + prism）**——
对齐 Obsidian Prism 的 obsidian 底色 + cobalt 强调色 + prism 棱镜分光风格，纯 CSS，无需后台进程。

切换：

```bash
python3 tools/render_docs.py --theme prism      # 黑曜棱镜（当前）
python3 tools/render_docs.py --theme neon       # 霓虹矩阵
python3 tools/render_docs.py --theme terminal   # 赛博终端
python3 tools/render_docs.py --theme vapor      # 全息紫调
python3 tools/preview_themes.py                 # 生成 预览-主题.html 四套并排对比
```

主题只影响观感，不改变任何正文与代码；四套都带 `@media print`，导出 PDF 保留深色底。

## 代码约定

- 语言 Java，JDK 8，全部通过 `javac` 编译。
- **平铺优先**：不用三元嵌套、不在一行塞多个动作、不用 lambda 写核心逻辑。
- 变量名写全（`left` / `windowSum` / `maxLength`），关键步骤都有中文注释。
- 时间复杂度优先：先给最优解，写法比朴素解更啰嗦也要保证看得懂。

## 重新生成

```bash
cd 09-fast-learn
python3 tools/assemble_problems.py     # 汇总 78 题的题面（读 08 的本地数据 + data/official_more.json）
python3 tools/extract_ref.py           # 抽取已验证的参考实现
python3 tools/render_docs.py           # 用 data/drafts 渲染 题解/*.md
python3 tools/compile_check.py         # 全量 javac 校验
python3 tools/link_list.py             # 回填 05 的链接 + 生成 00-题解总览
```

## OD 题解管线（63 题，与上面互不相干）

同事提供的 2023-08 截图包（已归档到 `data/od_pack/images/`）→ `OD-题解/` 的专用链路：

```bash
python3 tools/od_prepare.py            # OCR 文本清洗切段 -> data/od_pack/ocr/*.json（依赖 scratch 的 OCR 结果）
python3 tools/od_meta.py               # 63 题的考点归类 / 母题映射 / 学习顺序编号
python3 tools/od_render.py             # 生成 OD-题解/ 骨架（保留已写好的 QA 段，幂等）
python3 tools/od_overview.py           # 重生 OD-题解/00-OD题解总览.md（含进度/梯队/挂靠表）
python3 tools/od_audit.py              # 独立审计：抽第三节代码真 javac + 重跑实测表
python3 tools/od_audit.py 47 25        # 只审计指定编号
```

- OCR 工具源码已归档 `tools/bin/ocr_vision.swift`（macOS Vision，`swiftc -O ocr_vision.swift -o ocr` 即可重建）。
  ⚠️ `read_file` 对图片只返回占位符看不见图，看原图唯一可靠方式是再跑一次这个 OCR。
- `od_audit.py` 是验收口径：done/partial/todo 三态 + 编译 + 样例重跑，不信任何自述报告。
- 本目录不参与 render_docs.py / compile_check.py，手写内容不会被覆盖。

补齐缺失题面（联网，需能访问 leetcode.cn）：

```bash
python3 tools/fetch_missing.py         # 只抓 data/problems.json 里标记 incomplete 的题
python3 tools/fix_examples.py          # 示例排版异常时，重抓原始 HTML 再解析
```

## 数据来源

- 题面/示例/约束：力扣官方 `translatedContent`（缓存在 `data/official_more.json`、`data/raw/`）。
- 考频与排序：`08-题单热度/data/` 里 CodeTop 华为/小米考频 + OD 真题映射。
- 参考实现：`08-题单热度/data/sols.json`（已通过测试用例验证）。