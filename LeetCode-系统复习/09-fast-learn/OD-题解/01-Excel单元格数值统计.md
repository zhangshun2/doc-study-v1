---
odOrder: 1
title: "Excel单元格数值统计"
topic: "字符串模拟"
essence: "递归求值/表达式"
lcRef: ""
ocrDate: "2023-08-12"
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


# 01 · Excel单元格数值统计

> [!abstract] 30 秒速览
> - **考点**：字符串模拟 ｜ **内核**：递归求值/表达式
> - **可挂靠母题**：无直接对应 —— 属于 OD 特有的「长题面 + 按规则翻译」型，考点在读题与模拟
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

> 原图：`data/od_pack/images/Excel单元格数值统计.jpg`

### 题目描述

ExcelQ工作表中对选定区域的数值进行统计的功能非常实用。
仿照Excel的这个功能，请对给定表格中选中区域中的单元格进行求和统计，并输出统计结果。
为简化计算，假设当前输入中每个单元格内容仅为数字或公式两种。
如果为数字，则是一个非负整数，开汝口3、77
如果为公式，则固定以=开头，且仅包含下面三种情况：
1.等于某单元格的值，例如=B12
2. 两个单元格的双目运算（仅为+或-），开汝口=C1-C2、C3+B2
3.单元格和数字的双目运算（仅为+或-），开多ロ=B1+1、100-B2
注意：
1.公式内容都是合法的，例如不存在，=C+1、=C1-C2+B3，=5、=3+5
2. 不存在循环引用，例如A1=B1+C1、C1=A1+B2
3. 内容中不存在空格、括号

### 输入描述

第一行两个整数rows cols，表示给定表格区域的行数和列数，1<=rOWS<=20，1<=cols≤=26。
接下来rows行，每行cols个以空格分隔的字符串Q，表示给定表格values的单元格内容。
最后一行输入的字符串，表示给定的选中区域，开汝如A1:C2。

### 输出描述

一个整数，表示给定选中区域各单元格中数字的累加总和，范围-2,147,483,648～2,147,483,647

### 样例（OCR 顺序混乱，输入/输出标签常粘连）

13
1=A1+C13
输入
A1・C1

### 说明 / 备注（OCR 粘连严重，可能混入代码与噪声）

（=A1+C1）=4
1
3
CSDiy@清水乐四
2
53
10 12=C5
1556
78=3+C2
输入
6 =B2-A1 =C2
753
B2:C4
29
输出

### 备注

•表格的行号1~20，列号A~Z，例如单元格B3对应values［2］［11。
•输入的单元格内容（含公式）中数字均为十进制，值范围［O,100］。
•选中区域：冒号左侧单元格表示选中区域的左上角，右侧表示右下角，如可以为B2:C10、B2:B5、B2:Y2、B2:B2，无类似C2:B2、
C2:A1的输入。

### 参考代码（OCR，**不能直接编译**）

> 原博客给的是完整 ACM 版（`public class Main` + `Scanner`）。
> OCR 把括号、变量名、`sc` 大小写都搞坏了，**当思路参考可以，别指望跑起来**。
> 可编译版本见第三节。

```java
public class Main {
static string[][] table; //给定表格区域
static int rows; // 给定表格区域角行数
static int cols; // 给定表格区域的列数
static String start; // 选中区域的左上角位置
static string end; // 选中区域的右下角位置
public static void main(String[] args){
Scanner sc = new Scanner(System.in);
rows= sc.nextInt();
CO_S= sC.nextInt();
table= new String[rows][cols];
for(int i= O; i< rows; 1++){
for (intj=0;J< cols; J++){
table[1jL"= sc.next();
}
String[] range = sc.next().split(";");
start = range[o];
end = range 1";
System.out.printin(getResult());
}
start = rangeL@";
end = range[1];
System.out.printIn(getResult());
public static int getResult(){
int[] s= getPos(start);
int[] e= getPos(end);
int r1= s[o],C1=S[1];
int r2= e[o], c2 = e[1];
int ans=O;
for (int i= r1;i<= r2; it+){
for (intj=C1;J<=C2;J++){
ans += getcel1Val(table[2][丁]);
}
return ans;
//获取单元格所值
public static int getcellval(String cel1){
/*
* 单元格内容ceLL如果以"=”开头,则必然是公式
**/
if (cel1.charAt(0)=='="){
// fn是公式内容
String fn = cell.substring(1);
N/ 如果公式内容fn包含“+”,刚可能是两个单元格的双目运拿,也可能是单元格和数宁的双目运掌
if(fn.contains("+")){
return operate(fn.split("\\+"),true);
}
W/如果公式内寄fn包含””,则可能是两个单元椿的农目运貨,也可能是单元格和数字的双目运巢
else if(fn.contains("-")){
return operate(fn.split("-"),false);
}
//如果公式内寄n不包含“ド”和””,则必然等于某单元格的值,例如-B12
else{
return getPosVal(getPos (fn));
/*
* 单元格内容ceLL如果不以'='开头,则必然是数字,且是非负正数
**/
else {
return Integer.parseInt(cell);
//双目运章
public static int operate(String[] ops, boolean isadd){
int op1, op2;
if (isPos(ops[0])){
//双目运算
public static int operate(String[] ops, boolean isAdd){
int op1, op2;
1f(ISPOS(ops[O])){
// 如果操作数1是单元格
op1= getPosVal (getPos (ops[o]));
} else (
//如果超作数1是数字
op1= Integer.parseInt(ops[o]);
子
1f(ISPoS(ops[1])){
// 如果操作数2是单元格
op2= getPosVal(getPos (ops[1]));
} else {
// 如果爽作数2是数字
op2= Integer.parseInt(ops[1]);
if(1sAdd){
//加法运拿
return op1 + op2;
} else{
// 减法运草
return op1-op2;
子
// 解析单元格坐标为短阵坐标
public static int[] getpos(String pos){
int C= pos.charAt(0)-65;
int r = Integer.parseInt(pos.substring(1))- 1;
return new int[l {r, c};
//获取短阵对应坐标的值,并且更新矩阵对应单元格的内容
public static int getposVal(int[] pos){
intr= posLo",C= pos[1];
int val = getcellVal(table[r][C]);
table[r][c]= val +"";
return val;
// 判6一个内容是香为单元格坐标
public static boolean isPos(String str){
char c= str.charAt(@);
return C <= "Z' && C >="A';
影文章知识点与官方知识档案匹配,可进一步学习相关知识
Java技能树>首页>概览 127291 人正在系统学习中
影 文章知识点与官方知识档案匹配,可进一步学习相关知识
```

---

## 二、白话自问自答

> [!question] 问：一会儿 Excel、一会儿公式、一会儿选中区域，绕一大圈——这题到底让我干什么？

把包装全撕掉，题目只要你做一件事：

**给你一张小表格，每格要么是一个数字，要么是一个「指着别的格子算」的小算式；再给你一块矩形区域，把这块区域里每一格最终代表的数加起来。**

比如 `B1` 格写的是 `=A1+C1`，那 `B1` 等于几，取决于 `A1` 和 `C1` 是几。就这么个事。

> （注：OCR 原文作「开汝口3、77」「开多ロ=B1+1」，实际应为「**形如** 3、77」「**形如** =B1+1」——这一处认错把很多人引向「这是什么变量？」的死胡同，其实它只是在举例子。下面把纠正清单集中列一次。）

先把被 OCR 认坏的地方纠正过来，否则题意会读歪：

| OCR 原文 | 实际应为 | 为什么关键 |
| --- | --- | --- |
| 「ExcelQ工作表」「字符串Q」 | 「Excel 工作表」「字符串」 | `Q` 是识别噪声，不是变量名 |
| 「开汝口3、77」「开多ロ=B1+1」「开如口=C1-C2」「开汝如A1:C2」 | **「形如 3、77」「形如 =B1+1」「形如 =C1-C2」「形如 A1:C2」** | **全篇最坑的一处**。「形如」就是「举个例子」，不是「入口」也不是变量 |
| 「1\<rOWS\<=20，1\<cols≤=26」 | 「1<=rows<=20，1<=cols<=26」 | 表格最多 20 行 26 列，小得可怜——这暗示本题不需要任何优化 |
| 备注「单元格B3对应values［2］［11」 | 「B3 对应 `values[2][1]`」 | **行号从 1 起、下标从 0 起**，这一条决定你要不要 `-1` |
| 「值范围［O,100］」 | 「值范围 `[0,100]`」 | 字母 O 被认成数字 0 |
| 「例如不存在，=C+1、=C1-C2+B3，=5、=3+5」 | 「公式一定合法：**不存在** `=C+1`、`=C1-C2+B3`、`=5`、`=3+5`」 | 即：不会出现「列号没带行号」「三个操作数」「纯数字公式」这些花样 |
| 「用例」小节里的 `13` / `1=A1+C13` / `A1・C1` / `53` / `1556` / `753` | 见下面重新对齐的两组样例 | OCR 吃掉了空格：`5 3` 变成 `53`、`7 5 3` 变成 `753`、`1 3` 变成 `13` |

> [!NOTE] 为什么这题被归到「字符串模拟 + 递归求值」
> 它不考任何数据结构，考的是**把一段长题面逐条翻译成代码**。格式约束（`=开头`、只有 `+`/`-`、只有双目、无空格无括号）每一条都能直接变成一个 `if`。这种题的代码是「读」出来的，不是「想」出来的。

---

> [!question] 问：最笨的办法是什么？为什么不行？

**笨办法一：从头扫到尾，看到数字就加，看到公式就……当场卡住。**

因为 `C3` 写的是 `=3+C2`，而 `C2` 自己可能又是 `=D5-A1`。你根本不知道哪一格「已经可以算了」。最直白的补救是**反复扫整张表**：这一轮能算出几格就算，把公式换成数字，下一轮再扫，直到全表没有 `=`。能做对，但要维护「还有哪些格没算完」的外层循环和「这一轮有没有进步」的死循环检测，边界一堆，考场上 20 分钟全耗在这个循环上。

**笨办法二：先按依赖关系拓扑排序，从没有引用的格子开始一层层算。**

这是标准答案级别的做法，但对这题是**杀鸡用牛刀**：表格最多 20×26=520 格，而题面已经保证「不存在循环引用」。既然没有环，拓扑排序能保证的正确性递归也能保证，代码却短一半。

> [!TIP] 先给结论：**这题不用排序、不用管输入顺序**。递归天生就按依赖关系求值——需要谁就去问谁，问到是数字为止。下一问讲怎么想到这一步。

---

> [!question] 问：那「递归」这一步到底是怎么想到的？我在考场上怎么推出来？

先建一个画面，后面所有推理都靠它：

```text
把整张表格想成一间办公室，每个格子是一个同事，他只可能说两种话：

  · 自己脑子里记着一个数  ——  "我是 7"
  · 手上贴着张纸条问别人  ——  "你去问 B2 和 A1，拿回来相减告诉我"

你要统计一块区域，就得挨个走到这些同事面前问："你到底是几？"
```

关键问题来了：**你去问 `B4`，`B4` 说「你先去问 `B2` 和 `A1`」，你怎么办？**

你只能放下 `B4`，转身去问 `B2`；`B2` 如果也贴着纸条，你再转身问 `B2` 纸条上的人。**这个「放下当前问题、先去解决它依赖的子问题」的动作，本身就是递归。**你不需要设计它，只需要照抄你在办公室里会做的事。

于是那一步「啊原来如此」出现了：

> **求一个格子的值，和求公式里某个引用的值，是同一个动作。**
> 所以「求格子值」这个函数里面，居然可以再调用「求格子值」这个函数自己——递归成立。

```text
问 B4 ：你几？    B4: 我贴的是 =B2-A1，你先去问 B2 和 A1
  ├─ 问 B2 ：你几？   B2: 我就是 5        ← 到底了，返回 5
  └─ 问 A1 ：你几？   A1: 我就是 10       ← 到底了，返回 10
回到 B4：5 - 10 = -5，交差                ← 一路退回来
```

**递归的底（出口）在哪？** 写递归前必须先答这个。这里是：
**格子内容不以 `=` 开头 → 它就是数字 → `Integer.parseInt` 直接返回，不再往下问。**

**递归凭什么不会停不下来？** 因为题面保证了「不存在循环引用」。少了这条，`A1=B1+1` 且 `B1=A1+1` 会让两人互相转介、无限套娃，直接 `StackOverflowError`。**这就是为什么读长题面时「注意」小节一条都不能跳——它不是在啰嗦，它是在替你保证程序不炸。**

还剩最后一块拼图。`C3` 要问 `C2`，`C4` 也要问 `C2`，`B5` 还要问 `C2`——同一个同事被你反复拦住问同一件事。办公室的标准解法是：

> **谁答完了，就把答案用记号笔写在他脑门上。** 下次走到他面前直接看脑门，别张嘴问第二遍。

写成代码就是一行，它同时也是「记忆化」：

```java
table[r][c] = val + "";   // 把公式原地换成算出来的数字，下次秒答
```

这行最妙的地方：**不用额外开 visited 数组，也不用开 dp 数组**——`table` 本身就是备忘录。因为「已经算完的格子」和「本来就是数字的格子」在代码眼里长得一模一样（都不以 `=` 开头），第一关就返回了。**少一个数组，就少一类下标越界的 bug。**

---

> [!question] 问：能不能拿题目自己的样例，带我一格一格走一遍？

### 用例 1（把 OCR 粘连的文本还原干净）

```text
输入：                    输出：8
1 3
1 =A1+C1 3
A1:C1
```

表格就 1 行 3 列：

```text
          A        B         C
  1   ┌──────┬───────────┬──────┐
      │  1   │ =A1+C1    │  3   │
  1   └──────┴───────────┴──────┘
       └─────── 选中区域 A1:C1 ───────┘
```

主循环按 `j = 0 → 1 → 2` 走三格，每格调一次 `getCellVal`：

| 轮次 | 这一步读到什么 | 状态怎么变 | 答案怎么更新 |
| --- | --- | --- | --- |
| 1 | `table[0][0]` = `"1"`，不以 `=` 开头 → 走出口 `parseInt` | 无变化 | `ans = 0 + 1 = 1` |
| 2 | `table[0][1]` = `"=A1+C1"` → 去 `=` 得 `fn="A1+C1"`，含 `+` → 进 `operate` | 递归问 `A1`→1；递归问 `C1`→3；各自**写回脑门** | `1 + 3 = 4`，`ans = 1 + 4 = 5` |
| 3 | `table[0][2]` = `"3"`（本来就是数字）→ 走出口 | 无变化 | `ans = 5 + 3 = 8` |

输出 **8**，和题面一致。

盯住第 2 轮：**B1 自己不算数，它靠「回头查 A1 和 C1」算出来**——这就是递归。而且 `A1`、`C1` 谁先读、谁在左边，**完全不影响正确性**，因为递归是「按需拉取」，不是「按顺序扫描」。

### 用例 2（三种公式一次全用上）

原图这一块的 OCR 把纯数字行的空格全吃掉了：`1556` 是四个数字塞进三格（`cols=3`），`753` 是三个数字三格。按行对齐后取 `15 5 6` 和 `7 5 3`：

```text
输入：                    输出：29
5 3
10 12 =C5
15 5 6
7 8 =3+C2
6 =B2-A1 =C2
7 5 3
B2:C4
```

```text
    A       B          C
  1 10      12         =C5
  2 15      5          6      ← B2、C2 在区域内
  3 7       8          =3+C2  ← 单元格 + 数字
  4 6       =B2-A1     =C2    ← 双单元格相减 / 纯引用
  5 7       5          3
            └─── 选中 B2:C4 ───┘
```

> [!NOTE] A2 到底是 15、还是 1（即 `1 55 6`）？
> 拆不精确不影响答案：选中区域 `B2:C4` 里**根本没用到 A2**，它只是静静躺在表格里。这也提醒我们：读 OD 样例时先找到「真正影响输出的那几个格子」，剩下的模糊处可以放过。

`B2:C4` = 行 2~4 × 列 B~C，**共 2×2 = 4 格**：

| 轮次 | 这一步读到什么 | 状态怎么变 | 答案怎么更新 |
| --- | --- | --- | --- |
| 1 | `B2` = `"5"` 数字 | — | `ans = 5` |
| 2 | `C2` = `"6"` 数字 | — | `ans = 11` |
| 3 | `B3` = `"8"` 数字 | — | `ans = 19` |
| 4 | `C3` = `"=3+C2"` → `fn="3+C2"` 含 `+` → `operate(["3","C2"], true)` | `isPos("3")` 为假（`'3'` 不在 A~Z）→ 当数字；`C2` 再递归一次得 6 | `3 + 6 = 9`，`ans = 28` |
| 5 | `B4` = `"=B2-A1"` → 不含 `+`、含 `-` → `operate(["B2","A1"], false)` | `B2`→5，`A1`→10（**`A1` 在区域外也照样能查**） | `5 - 10 =` **-5**，`ans = 23` |
| 6 | `C4` = `"=C2"` → 既无 `+` 也无 `-` → 走「等于某单元格」分支 | 直接 `getPosVal(C2)` = 6 | `ans = 29` |

输出 **29** ✅

第 5 轮藏着一个易被忽略的事实：**公式的结果可以是负数**。题面只说「单元格内容里的**数字**是非负整数 `[0,100]`」，输出范围下界却到 -2147483648——所以中间值用 `int` 存负数完全正常。

> [!WARNING] 负数会咬人：千万别「把算出的值代回公式字符串」
> 有人会想：`C2` 算出 6 了，我把引用它的公式文本 `=3+C2` 替换成 `=3+6`，不是更直白？**危险。** 一旦某格算出 `-5`，替换回去就成了 `=-5+D1`，再 `split("+")` 得 `["-5","D1"]` 看似没事，但若你顺手多切一次负号就变成 `["","5","D1"]`，`parseInt("")` 当场崩。
> **正确做法是「整格替换」**：`table[r][c] = val + ""` 把**一格的全部内容**换成 `"-5"`。它不以 `=` 开头，下次进函数第一关就当普通数字 `parseInt` 返回了——**带着负号的字符串根本走不到 split 那一步**。这才是本题递归结构真正的优雅之处：负数被天然挡在公式分支外面。

---

> [!question] 问：具体哪些地方最容易写错？

| 容易写错 | 正确写法 | 为什么会错 |
| --- | --- | --- |
| `fn.split("+")` | `fn.split("\\+")` | `String.split` 的参数是**正则**，`+` 在正则里是「重复一次以上」的量词，孤零零出现会抛 `PatternSyntaxException`。而 `-` 不是正则元字符，`split("-")` 侥幸能跑——这种「一半对一半错」最容易骗过自查 |
| `int r = Integer.parseInt(pos.substring(1));` | 末尾要 **`- 1`** | Excel 行号从 **1** 开始，数组下标从 **0** 开始。少减一个就整张表错位一行，查 `A20` 时下标 20 越界抛 `ArrayIndexOutOfBoundsException` |
| 区域循环写成 `for (int j = c1; j < c2; j++)` | 行列两个循环都必须 **`<=`** | 冒号右侧那格是**包含**在区域内的。我实测过这个改动：用例 1 输出 **0**（行循环 `i < e[0]` 一次都不进，整个答案直接归零），用例 2 输出 **13** 而不是 29 |
| 觉得 `table[r][c] = val + ""` 多余，删掉 | 必须留着 | 结果确实一样，复杂度天差地别。我造了个表格宽度上限 26 列的表，每格写成 `=前一格+前一格`（值 1,2,4,8…）：**带回写 0.05 秒出 67108863；删掉回写要 3.07 秒**，慢了 60 倍——而这只是一行 26 格，表格最多 20×26=520 格，链再长一点就是上亿次递归调用，直接超时。**一行写回把指数算法摁成了线性** |
| 用 `sc.nextLine()` 一次读一整行表格 | `sc.next()` 一个 token 一个 token 读 | 本题**空格是分隔符、不是数据**（题面第 3 条明说「内容中不存在空格」），`next()` 正好把 `1 =A1+C1 3` 切成三格。用 `nextLine()` 会把 `"1 =A1+C1 3"` 整条当一格，`parseInt` 立刻崩 |

> [!CAUTION] 还有个坑不在代码里，在「照抄参考代码」这件事上
> OCR 参考代码里 `isPos` 判的是首字母在 `'A'~'Z'`。如果你改成 `Character.isLetter(c)`，本地测全过；可万一数据混进小写 `b2`，它被认成单元格后 `charAt(0)-'A'` 算出 `33` —— **列下标 33 越界，或更坏：悄悄指到别的格，答案错了却毫无征兆**。同理 `pos.charAt(0)-65` 里的 `65` 是 `'A'` 的 ASCII，写成 `'A'` 编译器还能帮你检查类型，写 `65` 错了也没人知道。**能写成字符字面量就别写魔法数字。**

---

> [!question] 问：一句话怎么记住这题？

**「见 `=` 就拆，见坐标就去问那一格，问完把答案写在他脑门上。」**

再压一层：

- 三个 `if` 对应题面三种公式：含 `+` → 加，含 `-` → 减，都不含 → 纯引用；
- 不以 `=` 开头 → 递归出口，直接 `parseInt`；
- **写回 `table` 就是记忆化**，不用另开数组；
- 行号 `-1`、区域 `<=`、`split("\\+")`——这三个是纯抄写题，错一个就 0 分。

---

## 三、考场版（ACM 模式，可编译）

下面是**实际编译运行过的**完整 ACM 版（`javac Main.java` 通过，两个官方样例输出 8 / 29）：

```java
import java.util.Scanner;

public class Main {
    static String[][] table;   // 表格区域，存「原始文本」，算完就地换成数字
    static int rows, cols;
    static String start, end;  // 选中区域的左上角 / 右下角

    public static void main(String[] args) {
        // ========== 读入形态 ==========
        // 第一行：rows cols（1<=rows<=20，1<=cols<=26）
        // 接下来 rows 行，每行 cols 个以空格分隔的字符串（数字或 =开头的公式）
        // 最后一行：选中区域，如 B2:C4
        Scanner sc = new Scanner(System.in);
        rows = sc.nextInt();
        cols = sc.nextInt();
        table = new String[rows][cols];
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < cols; j++)
                table[i][j] = sc.next();   // 题面保证单元格内无空格，next() 正好切一格

        String[] range = sc.next().split(":");
        start = range[0];
        end = range[1];

        // ========== 输出格式 ==========
        // 一个整数：选中区域各单元格数值的累加总和
        System.out.println(getResult());
    }

    // 遍历选中区域（含四个边界）逐格求值累加
    static int getResult() {
        int[] s = getPos(start);
        int[] e = getPos(end);
        int ans = 0;
        for (int i = s[0]; i <= e[0]; i++)        // 必须是 <=，右下角那格算在内
            for (int j = s[1]; j <= e[1]; j++)
                ans += getCellVal(table[i][j]);
        return ans;
    }

    // 求一段「单元格内容文本」的数值：可能是数字，也可能是公式
    static int getCellVal(String cell) {
        if (cell.charAt(0) == '=') {
            String fn = cell.substring(1);                    // 去掉开头的 =
            if (fn.contains("+")) return operate(fn.split("\\+"), true); // + 是正则元字符，要转义
            if (fn.contains("-")) return operate(fn.split("-"), false);
            return getPosVal(getPos(fn));                     // 不含运算符：就是 =B12 这种纯引用
        }
        return Integer.parseInt(cell);                        // 递归出口：纯数字
    }

    // 双目运算：ops[0] 加/减 ops[1]，每个操作数可能是单元格也可能是数字
    static int operate(String[] ops, boolean isAdd) {
        int op1 = isPos(ops[0]) ? getPosVal(getPos(ops[0])) : Integer.parseInt(ops[0]);
        int op2 = isPos(ops[1]) ? getPosVal(getPos(ops[1])) : Integer.parseInt(ops[1]);
        return isAdd ? op1 + op2 : op1 - op2;
    }

    // "B12" -> [行下标 11, 列下标 1]；Excel 行号从 1 起，数组从 0 起，所以 -1
    static int[] getPos(String pos) {
        int c = pos.charAt(0) - 'A';
        int r = Integer.parseInt(pos.substring(1)) - 1;
        return new int[]{r, c};
    }

    // 取坐标处的值，并把它写回表格（记忆化：下次再问这格就秒答）
    static int getPosVal(int[] pos) {
        int r = pos[0], c = pos[1];
        int val = getCellVal(table[r][c]);
        table[r][c] = val + "";   // 删掉这行结果仍正确，但公式链一长就指数爆炸超时
        return val;
    }

    // 判一个内容是不是单元格引用：首字母在 A~Z 就是，否则就是数字
    static boolean isPos(String str) {
        char c = str.charAt(0);
        return c >= 'A' && c <= 'Z';
    }
}
```

**已实测**（`javac Main.java` 通过，`java Main` 跑真实输入）：

| # | 输入 | 期望 | 实际输出 |
| --- | --- | --- | --- |
| 1 | `1 3` / `1 =A1+C1 3` / `A1:C1` | 8 | **8** ✅ |
| 2 | `5 3` / `10 12 =C5` / `15 5 6` / `7 8 =3+C2` / `6 =B2-A1 =C2` / `7 5 3` / `B2:C4` | 29 | **29** ✅ |
| 3 | `3 1` / `1` / `=A1+1` / `=A2+1` / `A1:A3` | 6 | **6** ✅（验证链式引用） |
| 4 | `1 4` / `5 10 =A1-B1 =C1+3` / `A1:D1` | 8 | **8** ✅（验证负数被后续公式再引用） |
| 5 | `1 4` / `1 =A1+10 =B1+1 =C1+B1` / `A1:D1` | 47 | **47** ✅（1+11+12+23，验证嵌套公式） |
| 6 | `2 1` / `10` / `-3` / `A1:A2` | 7 | **7** ✅（验证表格直存负数不走 split） |
| 7 | `1 2` / `=100-B1 40` / `A1:A1` | 60 | **60** ✅（验证「数字在左」的公式） |
| 8 | 26 列（表格宽度上限）、每格 `=前一格+前一格`，值 1,2,4,8… | 67108863 | **67108863**；带写回 0.05s，删掉写回那行 **3.07s**（慢 60 倍） |

> [!IMPORTANT] 关于「能不能用 `sc.next()`」
> 本题**空格是分隔符、不是数据**（题面第 3 条：「内容中不存在空格、括号」），所以 `next()` 一个 token 一格恰好。
> 反过来，`nextInt()` 读完 `cols` 后接一个 `nextLine()` 会吃到行末残留的空字符串——这是另一类经典坑。**本题一律用 `next()` 就读不到这个问题**，这也是推荐写法的原因。
> （如果哪天题目改成「单元格内容允许含空格」，就必须换成 `nextLine()` + 自己按固定宽度切，那是另一类题了。）

## 四、易错点与自测

### 易错点对照表

| 容易写错 | 正确写法 | 为什么会错 |
| --- | --- | --- |
| `fn.split("+")` | `fn.split("\\+")` | `split` 参数是**正则**，`+` 是量词，单独出现抛 `PatternSyntaxException`；而 `-` 不是元字符，`split("-")` 侥幸能跑——一半对一半错最容易骗过自己 |
| `getPos` 里忘了 `- 1` | `parseInt(pos.substring(1)) - 1` | Excel 行号从 1 起、数组下标从 0 起。不减就整体错位一行，查 `A20` 时下标 20 直接越界 |
| 区域循环写 `i < e[0]` / `j < e[1]` | 两个循环都要 **`<=`** | 右下角那格算在区域内。实测：用例 1 变 **0**（一行都没扫），用例 2 变 **13** |
| 删掉 `table[r][c] = val + ""` | 留着 | 不影响正确性，但会指数爆炸。实测 26 格倍增链：带写回 0.05s，不带 3.07s |
| 把算出的值代回公式文本（`=3+C2` 改成 `=3+-5`） | 只把**整格内容**换成 `val + ""` | 一旦 `-5` 混进公式串，再按运算符 `split` 会切出空串 `""`，`parseInt("")` 当场崩 |

### 闭卷自测

回答不上来就说明还没懂，回到第二节对应小节重看：

1. **题面那句「不存在循环引用」删掉的话，本代码会发生什么？为什么它不是性能问题而是正确性问题？**
   （参考方向：`A1=B1+1`、`B1=A1+1` 会让两个函数互相转发、永远到不了出口，最终栈溢出——注意这不是「算得慢」，是「根本算不出来」。）

2. **为什么 `getCellVal` 接收的是「格子内容字符串」而不是「格子坐标」？这两个设计选一个就行吗？**
   （参考方向：主循环手里的就是内容串；而「坐标 → 取内容 → 算值 → 写回」这一串必须捆在一起才能做记忆化，所以真正应该拆成两个函数：`getCellVal(内容)` 管求值，`getPosVal(坐标)` 管取内容并写回。把它们合并也能做对，但写回那行就没地方放了。）

3. **本题如果把写回去掉，耗时从 0.05s 变成 3.07s。为什么同样是「递归」，有的递归不去重也不会慢，这里却必须去重？**
   （参考方向：`C1=A1+A1` 这种「同一格被引用两次」会形成一棵分枝树，引用次数沿链指数增长；而线性链 `C1=B1+1` 每格只被问一次，不写回也不会爆炸。**会爆炸的是「扇出」，不是「深度」。**）

4. **为什么主循环能假定 `fn.split("+")` 出来恰好两个元素？这个假定是从题面哪句话来的？**
   （参考方向：「不存在 `=C1-C2+B3`」加上「不存在括号」，保证一个公式里不会同时出现两种运算符、也不会出现三个操作数。真来了混用（比如 `=A1+B1-C1`）会怎样？我实测过：`contains("+")` 先进加号分支，`split("\\+")` 得到 `["A1","B1-C1"]`，第二块当作坐标去算下标，报 `NumberFormatException: For input string: "1-C1"`。**题面这条保证就是代码不做混用处理的通行证。**）

5. **把选中区域从 `B2:C4` 改成 `B2:B2`，代码还能跑对吗？`getPos` 处理 `Z20` 时列下标算出来是几？**
   （参考方向：单格区域下 `s` 与 `e` 相同，两个 `<=` 循环各转一次，刚好只加那一格。`Z20` → 列 `'Z'-'A' = 25`、行 `20-1 = 19`，均在 `cols<=26`、`rows<=20` 范围内，不越界。）

---

> [!info] 关联
> - ACM 输入输出壳：[[01-ACM输入输出通用模板]]
> - 本目录总览：[[00-OD题解总览]]
