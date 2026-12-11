---
odOrder: 24
title: "增强的strstr"
topic: "字符串匹配"
essence: "通配/忽略规则匹配"
lcRef: "44"
ocrDate: "2023-08-27"
source: "CSDN 专栏《华为OD机考》@清水乐园（2023-08）"
status: "已补全"
---

<style>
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
</style>


# 24 · 增强的strstr

> [!abstract] 30 秒速览
> - **考点**：字符串匹配 ｜ **内核**：通配/忽略规则匹配
> - **可挂靠母题**：思路对应力扣 LC 44 ｜ ⚠️ **本地 78 篇笔记里没有这一篇**，不要去找双链，只能当力扣题号看
> - **来源**：2023-08 CSDN 专栏截图（作者 清水乐园），**非最新考期**，当练手用

> [!warning] 关于下面的「OCR 原文」
> 这份题面是从 **截图** 里用 macOS Vision 识别出来的，**没有人工校对过**。已知问题：
> - 全角标点混进正文、代码缩进丢失、行号残留；
> - 形近/音近错字（例：「电着」应为「电箱」、「1」与「l」互串、「O」与「0」互串）；
> - 「用例」小节的**输入/输出标签常常粘连错位**，数字和说明混排。
> 
> **原文照录、不改一字**，真实含义在后面的「白话自问自答」里讲清楚。
> 需要精确题面时，去 `data/od_pack/images/` 看原图（文件名即题名）。

## 一、题干（OCR 原文照录）

> 原图：`data/od_pack/images/增强的strstr（Java）.jpg`

### 题目描述

C 语言有一个库函数Q：char *strstr（const char *haystack, const char *needle），实现在字符串 haystack 中查找第一次出现字符串
needle的位置，如果未我到则返回 null。
现要求实现一个strstr的增强函数，可以使用带可选段的字符串来模糊查询，与strstr一样返回首次查找到的字符串位置。
可选段使用“『”标识，表示该位置是可选段中任意一个字符即可满足匹配条件。比如“a［bc］表示可以匹配“ab“或“ac”。
注意目标字符串中可选段可能出现多次。

### 输入描述

与strstr函数一样，输入参数是两个字符串指针，分别是源字符串和目标字符串。

### 输出描述

与strstr函数Q不同，返回的是源字符串中，匹配子字符串相对于源字符串地址的偏移（从O开始算），如果没有匹配返回-1。
补充

### 样例（OCR 顺序混乱，输入/输出标签常粘连）

abcd
输入
b［cd］
1
输出

### 说明 / 备注（OCR 粘连严重，可能混入代码与噪声）

源字符串中必定不包含『；目标字符串中『必定成对出现，且不会出现嵌套。
输入的字符串长度在［1,100］之间。

### 参考代码（OCR，**不能直接编译**）

> 原博客给的是完整 ACM 版（`public class Main` + `Scanner`）。
> OCR 把括号、变量名、`sc` 大小写都搞坏了，**当思路参考可以，别指望跑起来**。
> 可编译版本见第三节。

```java
import java.util.Scanner;
import java.util.regex.Matcher;
3 import java.util.regex.Pattern;
public class Main {
public static void main(String[] args){
Scanner sC= new Scanner(System.in);
String src = sc.nextLine();
String tar= sc.nextLine();
System.out.printIn(getResult(src, tar));
public static int getResult(String src, String tar){
String tar= sc.nextLine()i
System.out.printIn(getResult(src,tar));
public static int getResult(String src, String tar){
Matcher matcher= Pattern.compile(tar) .matcher(src);
if (matcher,find()){
return src.indexof(matcher.group());
} else{
return -1;
影 文章知识点与官方知识档案匹配,可进一步学习相关知识
127286 人正在系统学习中
Java技能树〉首页>概览
清水乐园
已关注
★口洋半
专栏目录
```

---

## 二、白话自问自答

> [!question] 问：绕了一圈 C 语言的 `strstr`，这题到底让我干什么？
> **给你两条字符串。第二条里可以夹 `[...]`，意思是「这一格，填括号里任意一个字母都算对」。让你找出第一条里第一次能被第二条匹配上的位置，输出下标（从 0 开始），配不上就输出 -1。**
>
> `strstr` 本人是死板的：`b[cd]` 就是 `b`、`[`、`c`、`]` 四个字符，得原样找到才算。这题给它加了个「选择题」语法——`[...]` 不再是一串字符，而是**一格**。所以叫「增强版」。
>
> **一个 `[...]` 不管括号里有几个字母，永远只吃掉源串里的 1 个字符。** `b[cd]` 匹配的是长度 **2** 的子串（`bc` 或 `bd`），不是长度 4。括号里的字母是「候选名单」，不是「要逐个匹配的内容」。
>
> 我把原图重新识别了一遍，题面按下面这版理解（第一节 OCR 照录不动，别照着背）：
>
> | OCR 原文 | 实际应为 | 为什么 |
> | --- | --- | --- |
> | 「如果未**我**到则返回 null」 | 「如果未**找**到则返回 null」 | 同音错字 |
> | 「可选段使用「『」标识」 | 可选段用**半角方括号 `[` `]`** 标识 | OCR 把全角 `［` 认成了书名号 `『`。**全文所有 `『` 都读作 `[`** |
> | 「比如"a［bc］表示可以匹配"ab"或"ac"」 | 「比如 `a[bc]` 表示可以匹配 `ab` 或 `ac`」 | 注：OCR 原文作「a［bc］」，实际应为半角 `a[bc]`；引号位置也被识别乱了。**这个例子正好印证了「一段 `[..]` 只吃 1 个字符」**——`a[bc]` 匹配的是长度 2 的 `ab` / `ac`，不是长度 4 |
> | 「偏移（从**O**开始算）」 | 「从 **0** 开始算」 | 字母 O / 数字 0 互串 |
> | 「源字符串中必定不包含『」 | 「源字符串中必定**不含方括号**」 | 这条是在给你免除歧义：**只有目标串 tar 里才有 `[` `]`** |
> | 「目标字符串中『必定成对出现，且不会出现嵌套」 | `[` 与 `]` **成对、不嵌套** | 意味着拆括号时不用写栈，一个 `indexOf` 就够 |
> | 「长度在［1,100］之间」 | 两条串长度都在 `[1, 100]` | 全角括号。**这个规模决定了不需要 KMP** |
> | 「输入参数是两个字符串指针」 | 实际输入就是**两行，一行一条串** | 这是从 C 函数签名抄来的口吻，ACM 模式里没有指针 |
>
> 第一节那块标签粘连的样例文本，重新对齐成这样：
>
> | | 内容 |
> | --- | --- |
> | 输入（第 1 行，源串 src） | `abcd` |
> | 输入（第 2 行，目标串 tar） | `b[cd]` |
> | 输出 | `1` |
> | 说明（原图） | 相当于在源字符串中查找 `bc` 或者 `bd`，`bc` 相对 `abcd` 的偏移是 1 |

> [!question] 问：最笨的办法是什么？为什么不行？
> 这题的「笨办法」有点反常——**它慢不出问题，错才出问题**。原博客给的正是那个又快又错的写法。
>
> **笨法一：把 tar 直接丢给正则 `Pattern.compile(tar)`（原博客的写法）。**
>
> ```java
> Matcher m = Pattern.compile(tar).matcher(src);   // 博主的写法
> if (m.find()) return src.indexOf(m.group());
> ```
>
> 样例能过：`b[cd]` 在正则里恰好是「`b` 后面跟一个 c 或 d」，`find()` 命中 `bc`，偏移 1。**但它只是碰巧撞对。** 正则的方括号语义跟这题的可选段几乎一样，可**正则还多认一大堆元字符**，而题目从没说这些字符不许出现在串里：
>
> | src | tar | 按题意应答 | 正则实际返回 | 正则把 tar 理解成了什么 |
> | --- | --- | --- | --- | --- |
> | `axbc` | `x.` | **-1**（源串里没有小数点） | `1` ❌ | `.` = 任意一个字符 |
> | `aaa` | `a*` | **-1**（源串里没有星号） | `0` ❌ | `*` = 前面的 a 重复 0 次以上 |
> | `ab` | `[ab]+` | **-1**（源串里没有加号） | `0` ❌ | `+` = 量词，不是普通字符 |
>
> 这三行我都在本机实测过，正则版全部给出非 -1 的错答案。**「抄现成正则」在这题是个陷阱，因为考点恰恰是叫你自己实现这套匹配。**
>
> > [!CAUTION] 正则版还埋着两个额外 bug，就算字符集侥幸安全也照样翻车
> > ① `src.indexOf(m.group())` 找的是「匹配到的那段文本」在 src 里**第一次**出现的位置。若这段文本在前面别处也出现过，返回的是那个**更小的错下标**。
> > ② `*`、`?` 这类正则能匹配**空串**，`m.group()` 拿到 `""`，而 `indexOf("")` 永远返回 0。
> > 正解该用 `m.start()` 取偏移——不过我们压根不打算用正则，只需记住一句：**别用 `group()` 反查下标**。
>
> **笨法二：把 `[cd]` 当成字面 4 个字符，直接 `src.indexOf(tar)`。**
> 那就是原版 `strstr`。样例里 `abcd` 哪含 `b[cd]` 这串文本，返回 -1。**错在把「候选名单」当成了「要匹配的内容」。**
>
> **笨法三：把方括号穷举展开成一条条具体串，逐个 `indexOf`。**
>
> ```text
> tar = [ab][ab][ab][ab]…  ← 10 段，每段 2 个候选
> 展开出 2^10 = 1024 条串，每条再从头扫一遍 src
> 每段候选多一些，规模立刻指数爆炸；而且「首次位置」还得自己取 min
> ```
>
> **这才是本题真正的「慢点」：可选段的组合数是指数的。** 所以绝对不能展开组合，必须把 `[...]` 当成一个整体就地判断。把这点想明白，正解就只剩一条路了。

> [!question] 问：那关键的那一步到底是怎么想到的？
> **把 tar 做成一把「每格刻着候选名单的尺子」，长度固定，拿去往纸带上压。**
>
> ```text
> src（纸带，一格一个字符）   a   b   c   d
>                          ┌───┬───┬───┬───┐
>                          │ a │ b │ c │ d │
>                          └───┴───┴───┴───┘
>
> tar = b[cd]  →  尺子只有 2 格，每格刻一张「收哪些字符」的名单
>                ┌───────┬───────────┐
>                │   b   │   c 或 d  │   ← [cd] 压扁成一格，不是两格
>                └───────┴───────────┘
> ```
>
> > [!TIP] 顿悟点：把「字符串」重新看成「槽的序列」
> > 拆 tar 时，遇到 `[` 就一路读到 `]`，把这一整段**塞进一个槽**；遇到普通字符就自己占一个槽。
> > 拆完之后 tar 里**再也没有方括号**了，它变成 `m` 个槽，每个槽 = 一个小字符集合（允许名单）。
> > 于是「模糊匹配」被降级成「一一对应」：**第 k 个槽必须对上 src 的第 i+k 个字符，且那个字符必须在它的名单里。**
>
> 这一步一跨过去，剩下两件事自动变简单：
>
> 1. **长度定了。** `m` 个槽就是 `m` 个字符，匹配到的子串必然 `m` 长——不存在「跳过」「吞多个」这些破事，**未知量只剩下起点 `i` 一个**。
> 2. **那就枚举起点。** `i` 从 0 往右滑，尺子整体下移一格，逐格检查。**第一个全对的 `i` 就是答案**（题目要「首次」，从左往右扫天然满足）。
>
> ```text
>   尺子：tar = b[cd] 压成 2 格，[cd] 只吃 1 格
>       ┌────┬────┐   ← 槽0 名单 {b}   槽1 名单 {c,d}
>       │b   │c/d │      这一幅画的是尺子摆在 i=1 上
>       └────┴────┘
>  ┌────┬────┬────┬────┐
>  │ a  │ b  │ c  │ d  │   ← 纸带：src = abcd
>  └────┴────┴────┴────┘
>    i=0  i=1  i=2  i=3   ← 尺子能站的起点，最多到 n-m = 4-2 = 2
> ```
>
> 把三种摆法各自念一遍（✗ 表示内层循环当场 `break`）：
>
> ```text
>  i=0：尺子压住 a、b → 槽0 名单是 {b}，进来的是 a  ✗ 第一格就废，槽1 根本不看
>  i=1：尺子压住 b、c → 槽0 ✓、槽1 ✓ 两格全过        ★ return 1，收工
>  i=2：尺子压住 c、d → 槽0 名单是 {b}，进来的是 c   ✗（其实早轮不到它）
> ```
>
> 尺子 2 格、纸带 4 格，所以起点最多滑到 `i = 4 - 2 = 2`；**再往右尺子就掉出纸带了**——这就是循环条件 `i + m <= n` 的来历，不是背出来的。
>
> 复杂度：拆尺子 `O(m)` + 起点 `O(n)` × 每格检查 `O(m)` = **`O(n·m)`，n、m 都 ≤ 100，一万次比较，随便过。**
>
> > [!NOTE] 跟母题 LC 44「通配符匹配」对照，看它换了什么皮
> > 本地 78 篇题解里**没有** LC 44 这一篇（`题解/44-...` 是「400-第 N 位数字」，编号撞车，别点错双链），这里直接按题意对照：
> > - LC 44 的规则：`?` = 任意 **1** 个字符；`*` = 任意**长度**的串（含空串）。
> > - 本题的 `[cd]` ≈ LC 44 的 `?`：都是「只吃 1 格，但内容放宽」。
> > - **本题没有 `*`。** 而 LC 44 之所以必须上 DP 或双指针回溯，唯一的难度来源就是那个能吞任意长度的 `*`——长度不确定，状态就变成二维。
> > - 皮一换，本题长度固定 ⇒ 二维 DP 塌回一维，只剩「起点」一个循环变量。
> >
> > 所以以后看到通配符先问一句：**这套规则里有没有能变长度的符号？** 没有，就是两层循环的事；有，才考虑 DP。

> [!question] 问：能不能拿题目自己的样例，带我一轮一轮走一遍？
> 样例：`src = abcd`，`tar = b[cd]`。
>
> **第 0 件事：拆尺子。** 从左往右读 tar：
>
> | 读到 | 动作 | 槽列表 |
> | --- | --- | --- |
> | `b` | 普通字符，自成一槽，名单 `{b}` | `["b"]` |
> | `[` | 一路读到 `]`，整段一槽，名单 `{c,d}` | `["b", "cd"]` |
>
> 拆完 `m = 2`、`n = 4`，起点范围 `i ∈ [0, 4-2] = [0, 2]`。
>
> **逐轮执行表：**
>
> | 轮次 | 这一步读到什么 | 状态怎么变 | 答案怎么更新 |
> | --- | --- | --- | --- |
> | i=0, k=0 | src[0]=`a`，槽0 名单 `b` | `a` 不在名单 → `ok=false`，内层 break | ans 不动，`i++` |
> | i=1, k=0 | src[1]=`b`，槽0 名单 `b` | 在 → 进 k=1 | ans 不动 |
> | i=1, k=1 | src[2]=`c`，槽1 名单 `cd` | 在 → 内层跑完，`ok=true` | **`return 1`，结束** |
>
> 输出 `1`，和题面一致。第 2 轮匹配上的是子串 `bc`；若 src 换成 `abdc`，k=1 读到 `d`，`d` 也在名单 `cd` 里，照样返回 1。
>
> **再走一条有两个可选段的（同样实测过）：`src = zzbcdf`，`tar = [ab]c[de]f`**
>
> 拆尺子 → 槽 `["ab", "c", "de", "f"]`，`m = 4`，`n = 6`，`i ∈ [0, 2]`。
>
> | 轮次 | 这一步读到什么 | 状态怎么变 | 答案怎么更新 |
> | --- | --- | --- | --- |
> | i=0, k=0 | src[0]=`z`，名单 `ab` | 不在 → break，**后面 3 格一次都没读** | ans 不动 |
> | i=1, k=0 | src[1]=`z`，名单 `ab` | 不在 → break | ans 不动 |
> | i=2, k=0 | src[2]=`b`，名单 `ab` | ✓ → k=1 | |
> | i=2, k=1 | src[3]=`c`，名单 `c` | ✓ → k=2 | |
> | i=2, k=2 | src[4]=`d`，名单 `de` | ✓ → k=3 | |
> | i=2, k=3 | src[5]=`f`，名单 `f` | ✓ 四格全过 | **`return 2`** |
>
> 输出 2，匹配到的子串是 `bcdf`。
>
> > [!TIP] 盯着 i=0 那一行看
> > 第一个槽就不对，剩下三个槽**一次都没比较**。「早停」让实际运行次数远低于 `O(n·m)` 的上界——绝大多数起点在第一格就被枪毙了。这也是为什么写内层循环时 `break` 不要省。

> [!question] 问：哪里最容易写错？
> | 容易写错 | 正确写法 | 为什么会错 |
> | --- | --- | --- |
> | `int j = tar.indexOf(']');` | `int j = tar.indexOf(']', i + 1);` | 不传起点，永远返回**全串第一个** `]`。有两段可选时第二段算出的 `j` 比 `i` 还小，`substring(i+1, j)` 参数倒挂，直接抛 `StringIndexOutOfBoundsException`（实测 `zzbcdf` + `[ab]c[de]f` 就是崩）。**只有一段的样例反而看不出问题——样例过了不代表对** |
> | 读完 `[..]` 忘了跳 | 处理完一段后 `i = j;`（for 自带 `i++`，正好越过 `]`） | 忘了跳，`]` 被当成普通字符塞进槽里凭空多一格；更糟的是括号里的字母也各自成槽，`b[cd]` 被拆成 4 格，长度全错 |
> | `Pattern.compile(tar)` 交卷 | 自己拆槽、自己比 | 上面「笨法一」那三行实测：`.` `*` `+` 全被当成元字符 |
> | `for (int i = 0; i < n; i++)` | `for (int i = 0; i + m <= n; i++)` | 起点太靠右时 `src.charAt(i + k)` 越界抛异常；就算不越界，尺子已掉出纸带，比出来的也不是合法匹配 |
> | `slots.get(k).charAt(0) != src.charAt(i+k)` | `slots.get(k).indexOf(src.charAt(i+k)) < 0` | `charAt(0)` 只比了名单里的**第一个**候选，`[cd]` 退化成只认 `c`；`abdc` + `b[cd]` 会被漏判成 -1 |
> | `boolean ok` 声明在外层循环外面 | 每个起点都重新 `boolean ok = true;` | 提到外面，某轮失败后 `ok` 就一直是 `false`，之后所有起点全被跳过，答案永远是 -1 |
>
> > [!WARNING] 一个字符是不是「数据」，取决于题目规则，不取决于它长得像不像符号
> > 这题里 `[` `]` 有特殊含义，但 `.` `*` `?` 全是普通字母。你一旦请出正则，就等于偷偷把 `.` 也升级成了元字符——**上面所有翻车点的总根源都在这一句**。

> [!question] 问：一句话怎么记住这题？
> **先「压扁」再「滑尺」：把 `[..]` 整段压成尺子的一格（一格只吃一个字符），然后只滑起点、逐格问一句「你在不在这一格的名单里」。**
>
> 考场默念三问：
> 1. **有没有能吞多个字符的符号？**（有 `*` 才要 DP/回溯；本题没有 ⇒ 长度固定）
> 2. **括号里的东西是「内容」还是「候选名单」？**（名单 ⇒ 一段就是一格）
> 3. **要不要「首次」？**（要 ⇒ 起点从小到大扫，第一个成立就 `return`）

---

## 三、考场版（ACM 模式，可编译）

下面这份是在本地 `javac` 编过、跑过样例的版本（Java 8，可直接提交 ACM 模式）。
思路就是第二节那把尺子：**先把 tar 压成「槽」，再滑起点逐格比**。

```java
import java.util.Scanner;
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        // 读入形态：一行一个字符串，共两行。第一行 = 源字符串 src，第二行 = 带可选段的目标字符串 tar。
        // 必须用 nextLine()，不能用 next()：题面只说「长度在 [1,100]」，没限定字符集，
        // 源串里空格是有效数据。next() 遇到空格就断，"ab cd" 会被切成 "ab"，
        // 剩下的 " cd" 还会串到下一次读取里，整组输入全部错位。
        Scanner sc = new Scanner(System.in);
        String src = sc.nextLine();
        String tar = sc.nextLine();
        System.out.println(getResult(src, tar)); // 输出格式：一个整数。命中输出偏移量（从 0 算），没命中输出 -1
        sc.close();
    }

    public static int getResult(String src, String tar) {
        // 第 1 步：把 tar 拆成「槽」。
        //   一个普通字符 → 一个只认 1 个字母的槽；
        //   一段 [cd]    → 一个认 c 或 d 的槽。
        // 关键：不管方括号里塞了多少个字母，一个槽永远只吃掉源串里的 1 个字符。
        ArrayList<String> slots = new ArrayList<>();
        for (int i = 0; i < tar.length(); i++) {
            char c = tar.charAt(i);
            if (c == '[') {
                // 必须从 i + 1 往后找右括号；写成 tar.indexOf(']') 会永远返回全串第一个 ']'
                int j = tar.indexOf(']', i + 1);
                slots.add(tar.substring(i + 1, j));
                i = j;                            // 整段 [..] 一次性吃掉，下一轮从 ']' 之后开始
            } else {
                slots.add(String.valueOf(c));     // 普通字符自成一个槽
            }
        }

        // 第 2 步：滑起点。i = 猜的匹配起点。槽数 m 一旦定下来，匹配的串长度就是 m，
        //         所以 i 最多到 n - m，再往后纸带不够长，直接省掉。
        int n = src.length(), m = slots.size();
        for (int i = 0; i + m <= n; i++) {
            boolean ok = true;
            for (int k = 0; k < m; k++) {
                if (slots.get(k).indexOf(src.charAt(i + k)) < 0) { // 第 k 个槽装不下这个字符
                    ok = false;
                    break;                                        // 这个起点废了，立刻换下一个
                }
            }
            if (ok) return i;   // 题目要「首次」：i 从小到大试，第一个成立的就是答案
        }
        return -1;              // 所有起点全试过都不行
    }
}
```

> [!IMPORTANT] 为什么读入必须 `nextLine()`，不能 `sc.next()`
> 题面只约束「长度在 [1,100]」，**从没说字符串里只有字母**。空格在这类题里是实打实的数据：源串 `hello world` 里 `o w` 是能匹配上的（下标 4）。
> `next()` 以空白为分隔符，读到第一个空格就断，`hello world` 会被切成 `hello`，剩下的 ` world` 还会被下一次 `next()` 读走当成目标串——**整组输入从第二行起全部错位**，而且是静默错位，不报错。
> 一行一条串、且串内可能含空格，这是 `nextLine()` 的教科书适用场景。

> [!NOTE]
> 用 `String` 存「候选名单」再用 `indexOf(char)` 判断，是为了少写一个 `Set`。
> 名单最长 100 个字符，`indexOf` 最坏比 100 次，总计算量 `100 × 100 × 100 = 10^6`，稳过。
> 想更讲究可以换成 `boolean[256]` 的存在表，一次 `O(1)`，但这题没必要。

已实测：输入 `abcd` ↵ `b[cd]` → 输出 `1`，与题面样例一致。完整回归如下（`javac Main.java` 通过后，`printf '输入\n' | java Main`）：

| 输入（两行） | 程序输出 | 期望 |
| --- | --- | --- |
| `abcd` / `b[cd]` | `1` | 1（题面样例） |
| `abdc` / `b[cd]` | `1` | 1（`d` 也在名单里） |
| `zzbcdf` / `[ab]c[de]f` | `2` | 2（两段可选，匹配 `bcdf`） |
| `abc` / `xabc` | `-1` | -1（tar 比 src 长） |
| `ababab` / `b[ab][ab]` | `1` | 1（首次命中在 `bab`） |
| `hello world` / `o w` | `4` | 4（**空格按普通字符保留**，nextLine 没被切断） |
| `axbc` / `x.` | `-1` | -1（正则版会错答 1） |

---

## 四、易错点与自测

### 易错点速查

考前只扫这张表，五条按「翻车概率」从高到低排：

| 容易写错 | 正确写法 | 为什么会错 |
| --- | --- | --- |
| `tar.indexOf(']')` | `tar.indexOf(']', i + 1)` | 永远返回全串第一个 `]`，两段可选时 `j < i`，`substring` 参数倒挂直接抛异常。**样例只有一段，过了也不代表对** |
| `Pattern.compile(tar)` 交卷 | 自己拆槽自己比 | `.` `*` `+` `?` `\|` 被偷偷升级成元字符；实测 `axbc`+`x.`、`aaa`+`a*`、`ab`+`[ab]+` 三组全错 |
| 处理完 `[..]` 忘了 `i = j` | 显式把 `i` 跳到 `]` 的位置 | `]` 被当成普通字符塞进槽，括号里的字母也各自成槽，`b[cd]` 被拆成 4 格，长度全错 |
| `slots.get(k).charAt(0) != ...` | `slots.get(k).indexOf(...) < 0` | 只比了名单里第一个候选，`[cd]` 变成只认 `c`；`abdc`+`b[cd]` 会漏判成 -1 |
| `for (i = 0; i < n; i++)` | `for (i = 0; i + m <= n; i++)` | 起点太靠右会 `charAt` 越界崩掉；尺子掉出纸带的比较本身也无意义 |

> [!NOTE]
> 还有两条不在表里但同样致命的：**`boolean ok` 必须每个起点重新声明**（提到外层就一直 `false` 到底，永远返回 -1）、**读入必须 `nextLine()` 而非 `next()`**（见第三节那个 IMPORTANT）。

### 闭卷自测

1. **`tar = a[bc]d`，源串 `axyd` 里没有任何 `b` 或 `c`。程序最终 `return -1`——但请先答出：槽有几个？起点能滑到哪几个？内层一共做了几次字符比较？**（考「早停」和边界。答案：`m = 3` 个槽，`n = 4` ⇒ 起点只有 `i = 0、1`；i=0 时第 1 格 `a` 过了、第 2 格 `x` 不在 `{b,c}` 就 break，i=1 时第 1 格就 break，总共只比了 **3 次**，第 3 格从头到尾没被碰过）
2. **如果题目改成「源串里也可能出现 `[` 和 `]`」，你这套代码还能过吗？会错在哪个环节？**（考「题面那两条保证到底在保护谁」——槽的拆分就不再唯一，`[` 到底是普通字符还是候选段开头无法判断）
3. **为什么这题不用像 LC 44 那样上 DP 或双指针回溯？请用一句话点出那个决定性差别。**（考「长度是否可变」：本题一个槽固定吃 1 格，长度确定，未知量只剩起点）
4. **`src = abab`，`tar = [ab]b`。答案是 0 还是 2？如果你的程序返回 2，说清代码里哪一行保证了它不会返回 2。**（考「首次」是怎么被保证的：外层 `i` 从小到大 + `if (ok) return i` 立即退出，绝不继续找更小的可能）

---

> [!info] 关联
> - ACM 输入输出壳：[[01-ACM输入输出通用模板]]
> - 本目录总览：[[00-OD题解总览]]
> - 母题：力扣 LC 44（本地暂无笔记）
