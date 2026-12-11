---
title: "OD ACM 输入输出通用模板"
kind: "模板"
---


<style>
/* ===== 黑曜棱镜 Obsidian Prism · 与题解保持一致 ===== */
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
body::before {
  content: "";
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(880px 430px at 16% -10%, rgba(61,123,255,.20), transparent 62%),
    radial-gradient(720px 380px at 88% -4%, rgba(176,139,255,.12), transparent 60%),
    radial-gradient(640px 340px at 62% 106%, rgba(127,228,255,.07), transparent 62%);
}
.markdown-rendered { position: relative; z-index: 1; }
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
.markdown-rendered h2 {
  color: var(--op-cobalt-soft) !important;
  margin-top: 2.1em; padding-left: .65em;
  border-left: 3px solid var(--op-cobalt);
  border-bottom: none;
  text-shadow: 0 0 16px rgba(61,123,255,.28);
}
.markdown-rendered h3 { color: var(--op-ice) !important; margin-top: 1.55em; }
.markdown-rendered h3::before { content: "◈ "; color: var(--op-cobalt); opacity: .85; }
.markdown-rendered h4 { color: var(--op-iris) !important; }
.markdown-rendered strong { color: #ffffff !important; }
.markdown-rendered a {
  color: var(--op-cobalt-soft) !important;
  text-decoration: none;
  border-bottom: 1px solid rgba(61,123,255,.42);
}
.markdown-rendered code {
  background: #101725 !important;
  color: var(--op-ice) !important;
  border: 1px solid #1b2942;
  border-radius: 4px;
  padding: .1em .38em;
  font-size: .92em;
}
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
.markdown-rendered tbody tr:last-child td { border-bottom: none; }
.markdown-rendered hr {
  border: none; height: 1px;
  background: linear-gradient(90deg, rgba(61,123,255,.55), rgba(29,36,49,.9) 60%, transparent);
}
.markdown-rendered mark { background: rgba(61,123,255,.30) !important; color: #fff !important; }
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
</style>


# OD · ACM 输入输出通用模板

> [!abstract] 30 秒速览（先背这一段）
> - **记忆钩子**：先看「空格算不算内容」，再选读法；算法抽成 `static` 方法，壳芯分离。
> - **默认档**：`Scanner` + `useDelimiter("[\\s,\\[\\]{}]+")` —— 一行搞定，**不写 FastScanner**。
> - **类名必须 `Main`**，**只输出答案本身**，不加提示语。
> - 定位：OD 机考每道题的公共外壳，背一次，全场复用。

> [!tip] 一句话立场
> OD 的算法难度上限约等于力扣中等，但**挂掉的人里一大半是死在读入和输出格式上**。
> 这篇的存在理由：把「每道题都要重写、又每道题都一模一样」的那 20 行，压缩到 4 行并且固定下来。

> [!note] 下面这些判断的实证来源
> 本库 `OD-题解/` 收了 **63 道 OD 真题截图**（`data/od_pack/images/`），每道都自带完整 ACM 解答：
> 63/63 含 `Scanner`、61/63 含 `class Main`。据此统计出的**真实输入形态**：
>
> | 特征 | 题数 |
> |---|---|
> | 题面写「第一行…」 | 39 |
> | 题面写「第二行…」 | 17 |
> | 「接下来 N 行」 | 5 |
> | 明说空格分隔 | 16 |
> | 明说逗号分隔 | 2 |
> | **多组输入 / 读到 EOF** | **0** |
>
> 数据上限常见 `M≤15`、`N<100`、`rows≤20`、`cols≤26` —— 这正是本文**剔除 FastScanner** 的依据。

---

## 1. 为什么必须单独准备这个

OD 机考有两种模式，**决定你要不要自己写 I/O**：

| 模式 | 判题机给你什么 | 你要写什么 | 出现频率 |
|---|---|---|---|
| **ACM 模式** | 一个空（或近乎空）的 `public class Main { public static void main(...) }` 编辑框 + 题面 + 样例 | **读入解析 + 算法 + 输出拼装，一行不省** | **主流**，一/二/三题常见 |
| **核心代码模式** | 完整类壳 + 方法签名（力扣式） | 只填方法体 | 少数题 |

三个残酷事实：

1. **考场断网**，没有文档、没有 AI、不能查 `split` 的正则怎么写 —— 全靠背。
2. **预置外壳不可信**：有的题帮你写好 `Scanner sc = ...`，有的题甚至帮你读了第一行，有的题什么都不给。**华为不同考期、不同题号不一致**，只能按「全空」准备。
3. **判题是字符串精确比对**：多一个空格、少一行、`[1, 2]` 写成 `[1,2]`、该保留两位小数写成整数 —— **算法全对也 0 分**。

> [!note] 同一道题的两种写法，差的正是这篇的内容
> 以 [[01-3-无重复字符的最长子串|LC 3 无重复字符的最长子串]] 为例：核心代码模式 15 行，ACM 模式约 30 行。
> **多出来的 15 行，每道字符串题都完全一样。**

---

## 2. 选读法：只问自己一个问题

```mermaid
flowchart TD
    A["读题面输入示例"] --> B{"题面里的空格算内容吗？"}
    B -->|"算：一句话、含空格的字符串"| C["整行读 nextLine()"]
    B -->|"不算：数字、单词、数组"| D{"看数据量 n"}
    D -->|"n 小于等于 10^5，OD 绝大多数"| E["默认档 Scanner + useDelimiter"]
    D -->|"n 大于等于 10^5 且全是整数"| F["备选档 readLine().split"]
    C --> G["算法抽成 static 方法"]
    E --> G
    F --> G
    G --> H["输出严格照抄样例格式"]
```

**判断口诀：「题面里的空格算内容吗？」**

- **算** → 必须 `nextLine()` 整行读。典型：字符串解码、复原 IP 地址、含空格的句子、矩阵的一行 `1 0 1 0`（这里空格是分隔符，不算内容 → 走默认档；但若题目说「输入一句话」就是算）。
- **不算** → 默认档，`useDelimiter` + `next()`。

> [!warning] 空格「算不算内容」必须读题面确认，不能靠猜
> 反例：LC 3 的输入含空格（`"a b"` 答案是 3）。若用 `sc.next()`，只会读到 `a`，错答 1。
> 正例：矩阵题 `n=3` 后跟 `1 0 1` / `0 1 0` / `1 1 0`，空格是分隔符，用 `next()` 逐个读反而最舒服。

---

## 3. 默认档模板（背这个，其余当附录）

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        sc.useDelimiter("[\\s,\\[\\]{}]+");      // ← 全场唯一要背的一行

        String s = sc.next();                    // 按题面换读法，见下方速查表
        System.out.println(solve(s));            // 只输出答案，格式照抄样例
    }

    // 算法本体：核心代码模式下，直接把这个方法体交上去即可
    static int solve(String s) {
        // ... 你的算法 ...
        return 0;
    }
}
```

### 那一行分隔符为什么值 20 行

`useDelimiter("[\\s,\\[\\]{}]+")` 把 **空白、Tab、换行、逗号、方括号、花括号** 一次性全声明为分隔符。之后 `[1,2,3]`、`1 2 3`、`1,2,3`、多行混排 —— **同一套 `next()/nextInt()` 通吃**，不用现场判断该用哪种解析、不用手写 `StringTokenizer` 循环。

**为什么不写 FastScanner？** 算一笔账：

| | 背诵成本 | OD 实际需要的速度 |
|---|---|---|
| `Scanner` + 一行 delimiter | **1 行** | n=10⁴ 约 0.1s，时限通常 1s，**够用** |
| 自定义 `FastScanner` 类 | 约 20 行，考场盲打 2 分钟，还要记分隔符参数 | 只在 n ≥ 10⁵ 全整数时才有意义 |
| `br.readLine().split()` | **2 行** | 比 Scanner 快 10 倍，够救急 |

OD 题面 n 大多 ≤ 10³~10⁴，**FastScanner 是为不存在的性能问题付背诵成本**。默认档删掉它。

> [!caution] 唯一的例外
> 设了 `useDelimiter` 之后 **`nextLine()` 会失效**（分隔符已不是换行）。所以「空格算内容」的题和 `useDelimiter` **二选一**，不能同时用。

---

## 4. 五种输入形态速查

默认档（已设 `useDelimiter`）下的读法：

```java
// A. 一行一个整数
int n = sc.nextInt();

// B. 一行多个、空格分隔（最常见，如矩阵的一行）
for (int j = 0; j < n; j++) a[j] = sc.nextInt();   // 不用管换行，token 流自动跨行

// C. ⭐ 逗号分隔 / 带方括号 —— 华为特色，力扣见不到
//    题面写 [1,2,3] 或 1,2,3：设了 useDelimiter 后，读法和 B 完全一样
int[] a = new int[3];
for (int i = 0; i < 3; i++) a[i] = sc.nextInt();

// D. 不定个数，读到 EOF（OD 偶考）
while (sc.hasNextInt()) { int x = sc.nextInt(); }

// E. 一行一个字符串 / 混合
String word = sc.next();
double d = sc.nextDouble();
boolean b = sc.hasNext();
```

**整行读**（空格算内容时，**不要设 `useDelimiter`**）：

```java
Scanner sc = new Scanner(System.in);
int n = Integer.parseInt(sc.nextLine().trim());   // 单独一行给 n
String line = sc.nextLine();                       // 整行原样，空格保留
int[] a = Arrays.stream(line.split("[,\\s]+"))
                 .filter(x -> !x.isEmpty())
                 .mapToInt(Integer::parseInt).toArray();
```

---

## 5. 三个必踩的坑

> [!caution] 坑 1：`nextInt()` 后面接 `nextLine()` 读到空串
> `sc.nextInt()` 只吃掉数字，**换行符留在缓冲区**，下一句 `nextLine()` 直接读到那个空行 → `NumberFormatException` 或拿到空串。
> **解法**：中间补一句 `sc.nextLine();` 把残留换行丢掉。
> **这是 Java ACM 的头号挂题原因。**
>
> ```java
> int n = sc.nextInt();
> sc.nextLine();               // ← 必需，丢弃换行
> String line = sc.nextLine(); // 否则这里拿到 ""
> ```

> [!warning] 坑 2：输出格式是硬要求，不认「逻辑对」
> OD 逐字符比对 stdout。以下全部 0 分：提示语（`ans = 3`）、多一个空格、少一行、`[1, 2]` vs `[1,2]`、`3.0` vs `3.00`、末尾多打空行。
>
> ```java
> // 数组输出：自己拼，分隔符严格照抄样例
> StringBuilder sb = new StringBuilder();
> for (int i = 0; i < a.length; i++) {
>     if (i > 0) sb.append(",");          // 样例是逗号就写逗号，是空格就写空格
>     sb.append(a[i]);
> }
> System.out.println(sb);
>
> // 小数：String.format("%.2f", ans) 比 println(ans) 安全
> // 布尔：看清样例要 true/false 还是 1/0
> ```
>
> **动手前 10 秒：把样例的输出那几行逐字符看一遍，分隔符和有无方括号照抄。**

> [!tip] 坑 3：`Scanner` 读空 / 越界
> `sc.next()` 在没数据时抛 `NoSuchElementException`；空串输入（如 LC 3 允许 `s.length == 0`）会直接崩。
> 稳妥写法：`String s = sc.hasNextLine() ? sc.nextLine() : "";`，或对 `nextInt()` 先判 `hasNextInt()`。

---

## 6. 万一真遇到大数据量

按性价比排序，**从上面往下试，能停就停**：

```java
// 档位 2a（两行改造，其余代码一个字不改）
Scanner sc = new Scanner(new BufferedReader(new InputStreamReader(System.in)));

// 档位 2b（推荐，n=10⁵ 毫秒级）：一行读一行切，不定义任何类
BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
String[] tok = br.readLine().split("[,\\s]+");
int n = Integer.parseInt(tok[0]);
// main 上写 throws IOException，比每行 try/catch 少十几行

// 档位 3（仅当 n ≥ 10⁶ 或明确卡时限）：才考虑手写 StreamTokenizer / 字符数组读入
```

> [!note] 档位 2b 优于传统 FastScanner
> `br.readLine()` 是**一个方法名**；`StringTokenizer` 要处理「这行切完要读下一行」的循环，考场上容易写漏。
> 用 `readLine().split()` 拿到的是**整行的数组**，天然对齐「一行 n 个数」的题面结构，更不容易错。

---

## 7. 一份代码打两种模式（壳芯分离）

这是这篇模板最值钱的一条纪律：

```java
public class Main {
    public static void main(String[] args) {
        // ===== 壳：只有 ACM 模式需要，核心代码模式整段扔掉 =====
        Scanner sc = new Scanner(System.in);
        sc.useDelimiter("[\\s,\\[\\]{}]+");
        String s = sc.next();
        System.out.println(solve(s));
    }

    // ===== 芯：算法本体，永不碰 I/O，两种模式通用 =====
    static int solve(String s) {
        // ... 纯算法，参数进、返回值出 ...
        return 0;
    }
}
```

**规矩**：`solve` 里面**绝不出现 `System.out`、`Scanner`、静态可变字段**。

这样做的收益：

| 场景 | 操作 |
|---|---|
| 考 ACM 模式 | 交整份 |
| 考核心代码模式 | 只交 `solve` 的方法体，签名改成题面要求的那个 |
| 平时练力扣 | 直接抄 `solve` 进 `class Solution` |
| 调试 | 在 `main` 里塞 `System.out.println(solve("abcabcbb"))`，不用动算法 |

> [!tip] 顺带：`if` 挑战最大值可以压成 `Math.max`
> 算法本体里两处「比大小就更新」都建议写 `Math.max`：
> ```java
> windowStart = Math.max(windowStart, lastIndex[c] + 1);  // max 天然「只前进不后退」
> maxLength   = Math.max(maxLength, right - windowStart + 1);
> ```
> 第一个 `max` 直接顶掉了 `if (lastIndex[c] >= windowStart)` 整个判断 —— 没出现过（`-1+1=0`）、出现过但过期、出现过且在框里，三种情形一句话全包，还顺手把「左边界单调不减」写进了代码。
> 详见 [[01-3-无重复字符的最长子串]] 的「白话精讲」。

---

## 8. 考前 30 秒自查清单

进场后、写第一行代码前，默念这 6 条：

1. [ ] **类名 `Main`** 了吗？（`public class Main`，不是 `Solution`，不是自己的名字）
2. [ ] 空格**算不算内容**？算 → `nextLine()` 且**不设** `useDelimiter`；不算 → 设 `useDelimiter`。
3. [ ] 有没有 `nextInt()` 之后接 `nextLine()`？中间补 `sc.nextLine()` 了吗？
4. [ ] 空输入 / 单元素输入会崩吗？（`hasNextLine` 兜底、数组长度 0）
5. [ ] 输出**逐字符**对过样例了吗？分隔符、方括号、小数位数、行数、大小写。
6. [ ] 算法抽成 `static solve()` 了、里面没有 `print` 了吗？

> [!important] 最后一条建议
> 拿到题，**先把壳写完并用样例跑通**（哪怕算法只 `return 0`），确认 `main` 能读到数据、能打印，再往里填算法。
> 顺序反过来（先写算法、最后补 I/O）会在收尾阶段同时调两件事，时间不够时最亏。

---

## 9. 落地建议

- 把 **第 3 节默认档那 8 行**抄到一张纸上，考前手打 3 遍，形成肌肉记忆。
- 刷 [[03-华为OD题单]] 时，**凡是 ACM 题都强制自己写一遍壳**，别只在纸上想算法。
- 每碰到一种新的输入形态，回来往第 4 节的速查表里补一行 —— 这篇应该长成一份活的手册。

---

> [!info] 关联
> - 本篇是 [[03-华为OD题单]] 第 538 行、[[04-OD通关46题]] 第 173 行两条 TODO 的落地
> - 用法示例：[[01-3-无重复字符的最长子串]] 的「OD · ACM 模式版本」小节
> - 刷题入口：[[05-总题单]]
