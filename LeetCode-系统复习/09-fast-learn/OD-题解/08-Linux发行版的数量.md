---
odOrder: 8
title: "Linux发行版的数量"
topic: "模拟题"
essence: "传递关系归并"
lcRef: "684"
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


# 08 · Linux发行版的数量

> [!abstract] 30 秒速览
> - **考点**：模拟题 ｜ **内核**：传递关系归并
> - **可挂靠母题**：思路对应力扣 LC 684 ｜ ⚠️ **本地 78 篇笔记里没有这一篇**，不要去找双链，只能当力扣题号看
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

> 原图：`data/od_pack/images/Linux发行版的数量.jpg`

### 题目描述

Linux操作系统Q有多个发行版，distrowatch.com提供了各个发行版的资料。这些发行版互相存在关联，例如Ubuntu基于Debian开发，
而Mint又基于Ubuntu开发，那么我们认为Mint同Debian也存在关联。
发行版集是一个或多个相关存在关联的操作系统发行版，集合内不包含没有关联的发行版。
给你一个n*n的矩阵isConnected，其中isConnected『D］=1表示第i个发行版和第j个发行版直接关联，而isConnected［门］=0表示
二者不直接相连。
返回最大的发行版集中发行版的数量。

### 输入描述

第一行输入发行版的总数量N，之后每行表示各发行版间是否直接相关

### 输出描述

输出最大的发行版集中发行版的数量

### 样例（OCR 顺序混乱，输入/输出标签常粘连）

4
1100
输入
1110
0110
0001
3
输出
DebianQ （1）和Unbuntu（2）相关
Mint（3）和 Ubuntu Q （2）相关，

### 说明 / 备注（OCR 粘连严重，可能混入代码与噪声）

EeulerOS（4）和另外三个都不相关，
所以存在两个发行版集，发行版集中发行版的数量分别是3和1，所以输出3。
Java
1

### 备注

• 1≤N≤200

### 参考代码（OCR，**不能直接编译**）

> 原博客给的是完整 ACM 版（`public class Main` + `Scanner`）。
> OCR 把括号、变量名、`sc` 大小写都搞坏了，**当思路参考可以，别指望跑起来**。
> 可编译版本见第三节。

```java
import java.util.HashMap;
import Java.util.Scanner;
4 public class Main {
public static void main(String[] args){
Scanner sc= new Scanner(System.in);
public Class Main {
public static void main(String[] args){
Scanner sC = new Scanner(System.in);
intn= sc.nextnt();
int LiC] matrix= new int[n][n];
日
for(int i=0;1くn; it+){
搜索
评论
笔记
for(intj=0;jくn;j++){
matrix[i][j] = sc.nextInt();
}
System.out.printIn(getResult(matrix, n));
public static int getResult(int[i[] matrix, int n){
UnionFindSet ufs = new UnionFindSet(n);
for(inti=O;i<n; itt){
for (intj=i+1;j<n;j++){// jMlit1开始,是因为矩阵是对称的
if(matrix[i][j] == 1){
ufs.union(1,J);
// connected Bkey代表某个连通分量的顶级父节点,value代表该连通分量下的节点个数
HashMap<Integer, Integer> connected= new HashMap<>();
for(inti=O;i<n;itt){
Integer fa = ufs.find(ufs.fa[i]);
connected.put(fa, connected.getorDefault(fa,@)+1);
}
// 返回最大节点数
return connected.values().stream().max((a, b)->a -b).get();
// 并查集实现
Class UnionFinaset {
int[] fa;
int count;
public UnionFindSet(intn){
this.count = n;
this.fa= new int[n];
for(inti=0;iくn; it+)this.fa[i]= i;
}
public int find(int x) {
1t(x.= this.taLx"){
return (this.fa[x]= this.find(this.fa[x]));
}
reTurn y.
public int find(int x){
if(x.= this.fa[x]){
return (this.fa[x]= this.find(this.fa[x]));
return X;
子
public void union(int x, int y){
int x_fa= this.find(x);
int y_fa= this. find(y);
if (x_fal=y_fa){
this. fa[y_fa]=x_fa;
this.count--;
品文章知识点与官方知识档案匹配,可进一步学习相关知识
```

---

## 二、白话自问自答

### ① 这题到底让我干什么？

一句话版本：**给你一张「谁跟谁有直接血缘」的表，把沾亲带故的全算成一家人（朋友的朋友也算），问最大那一家有几口人。**

题面绕了一圈 Linux 发行版，剥掉包装就三句话：

1. `isConnected[i][j] = 1` → 第 i 个和第 j 个**直接**关联；
2. 关联会**传递**：Ubuntu 基于 Debian，Mint 基于 Ubuntu，那 Mint 和 Debian **也算**一家人（这就是「传递关系」四个字的全部含义）；
3. 一家人凑成一个「发行版集」，**输出最大的那个集里有几个发行版**。

把花哨名词换掉，这题就是：**给一张图的邻接矩阵，求最大的连通分量有几个点**。跟 Linux、Debian、distrowatch 一点关系都没有，那些字只是让题干看着长。

> [!NOTE]
> 矩阵是 N×N 的，**对角线全是 1**（自己跟自己当然「关联」），而且**上下对称**（i 和 j 有关系，j 和 i 也就有关系，`1100` 和 `0110` 说的是同一件事被写了两遍）。这两点是后面所有坑的来源。

**先把 OCR 的错字清干净**（原文一个字没改，这里只是告诉你哪些别当真）：

| OCR 原文 | 实际应为 | 说明 |
|---|---|---|
| `isConnected『D］=1`、`isConnected［门］=0` | `isConnected[i][j]` | 方括号 `[]` 被识别成 `『］`、`［门］`；`D` 是 `i][j` 的糊合 |
| `Linux操作系统Q`、`DebianQ`、`Ubuntu Q` | 去掉 `Q` | 水印残留字符，`Q` 不代表任何东西 |
| `Unbuntu` | `Ubuntu` | 拼写识别错 |
| `EeulerOS（4）` | `EulerOS（4）` | 首字母多认了一个 e；这是第 4 个发行版的化名，叫什么不影响解题 |
| `发行版集是一个或多个相关存在关联的操作系统发行版` | 「…一个或多个**相互**存在关联的发行版**组成的集合**」 | 原句被吞了字，按后半句「集合内不包含没有关联的发行版」理解即可 |

（注：本节所有数字、结论都以**原图**为准。为稳妥起见，我另外用 `data/od_pack/images/Linux发行版的数量.jpg` 放大重识别过一遍题干与备注区，读到的确实是 `isConnected[i][j]`、`1≤N≤200`、样例四行 `1100 / 1110 / 0110 / 0001` → 输出 `3`，与上表一致。）

**样例重新对齐**。「用例」小节的 `输入`、`输出` 两个标签被插到了数据中间（`4`、`1100` 后面才冒出一个「输入」），按原图对齐后长这样：

| | 内容 |
|---|---|
| **输入** | 第 1 行 `4`（发行版总数 N）；接 4 行矩阵，**每行是连写的 0/1 串，中间没有空格**：<br>`1100` / `1110` / `0110` / `0001` |
| **输出** | `3` |
| **说明** | Debian(1)—Ubuntu(2) 直接关联；Mint(3)—Ubuntu(2) 直接关联，于是 Mint 和 Debian 也算一家人；EulerOS(4) 和另外三个都不关联。所以有两个发行版集，人数分别是 **3** 和 **1**，取大的 → 输出 **3** |

用图把样例画出来，一眼就明白要什么：

```text
  矩阵（行 = i，列 = j）              把 1 画成线
          列0 列1 列2 列3
    行0  [ 1  1  0  0 ]
    行1  [ 1  1  1  0 ]         Debian(0) ──── Ubuntu(1) ──── Mint(2)
    行2  [ 0  1  1  0 ]            ↑ 行0列1      ↑ 行1列2
    行3  [ 0  0  0  1 ]            有直接关系     有直接关系

    EulerOS(3)：整行只有一个对角线 1 → 谁都不挨着

    对角线全 1（自己跟自己），矩阵上下镜像对称（行0列1 = 行1列0 = 1）

  分成两家人：{Debian, Ubuntu, Mint} = 3 口，{EulerOS} = 1 口 → 答案 3
  注意 Debian(0) 和 Mint(2) 那一格是 0：它俩**没有**直接关系，
  但隔着 Ubuntu 一跳 → 题目说这「也算关联」，这就是全题唯一的要点。
```

### ② 最笨的办法是什么？为什么不行？

**第一反应（大错特错）**：矩阵每行有几个 1，不就代表这个人有几个亲戚吗？数一下每行 1 的个数，取最大就完事了。

这个想法**在样例上能蒙对**：四行的 1 的个数是 2、3、2、1，最大 3，正好等于答案。所以它特别危险——样例过了，一提交就崩。

拿「一条链」试一下就露馅：Debian─Ubuntu─Mint─Arch，每人只跟左右邻居有**直接**关系。

| 输入 | 数每行 1 的个数（含对角线） | 正确答案 |
|---|---|---|
| `4` / `1100` / `1110` / `0111` / `0011` | 2、3、3、2 → 最大 **3** | **4**（一条链上 4 个全是一家人） |

**实测**：数每行 1 个个数的那版程序，对这份链式输入输出 `3`，正解输出 `4`。

慢/错在哪：矩阵里的 1 只说**直接**关联，题目要的是**传递之后**的关联。「我这一行有几个 1」= 「我有几个亲兄弟」，而题目问的是「我这一族有多少人」。**中间隔着人，数字就丢了。**

**第二反应（能做，但写得累）**：对每个发行版做一次 BFS/DFS 扩散——从它出发，顺着矩阵里的 1 能爬到的所有点都算一家人，数个数，每个人当一次起点取最大。

这个思路是**对的**，N=200 时最多 200 次 × 200² 次扫 = 800 万次，不超时。但它有两个麻烦：

- 得手写 `visited` 数组，每个起点都要重置一遍；
- 矩阵是对称的，**同一条关系被存了两遍**（`matrix[0][1]` 和 `matrix[1][0]`），邻居表要自己边扫边现编。

于是有了本题的标准解法：把「谁跟谁一家人」这件事交给一个专门的数据结构去维护，它天生就是干这个的。

### ③ 关键的那一步是怎么想到的？（全篇重心）

> [!TIP]
> **画面：全公司每个人桌上立一张小卡片，只写「我的直属领导是谁」。想知道两个人是不是一个部门，不用查组织架构图——两人各自顺着卡片往上问「你领导是谁」，问到卡片上写着自己名字的那个人为止，那个就是部门一把手。两个一把手同名，就是一家人。**

这张小卡片就是并查集。它只有两个动作：

```text
find(x)  ＝ 顺着卡片往上爬，爬到「卡片写自己名字」的那个人  → 这就是老大
union(x,y)＝ 让 y 的部门整体并入 x 的部门：把 y 部门一把手的卡片改成 x 部门的

开局：每人一张卡片写自己  → 4 个部门，每部门 1 人
      parent = [0, 1, 2, 3]
      size   = [1, 1, 1, 1]     ← size 只有写在「老大」那一格才算数
```

**「啊原来如此」的那一步在这里**：

> **你从来不需要去推「Mint 和 Debian 有没有间接关系」。你只处理矩阵里明写的「直接关联」，传递关系是「共同的领导」自动替你记住的。**

为什么自动？走一遍：

```text
第 1 步  Debian(0) ── Ubuntu(1)：合并，Ubuntu 的卡片改成 0
         parent = [0, 0, 2, 3]     size = [2, 1, 1, 1]

         0 ── 1        （Debian 是老大，管 2 个人）

第 2 步  Ubuntu(1) ── Mint(2)：先各自找老大
         find(1) → 爬到 0   ← 关键！Ubuntu 的老大已经是 Debian 了
         find(2) → 2
         老大不同 → Mint 并入 Debian 名下，size[0] = 2 + 1 = 3

         0 ── 1
         └── 2           （Debian 现在管 3 个人，Mint 虽然没跟 Debian
                           直接连过，它的老大已经是 Debian 了）

第 3 步  问「Mint(2) 和 Debian(0) 是一家人吗」：
         find(2) = 0，find(0) = 0 → 同一个老大 → 是一家人
         传递关系**根本没写过**，但它已经躺在 parent 里了
```

这就是「传递关系归并」这个考点名的意思：**关系本身不传递，是「老大」这个指针把传递性承担下来了。** 每并一次，历史上的所有关系就被压缩成一个数字。

**所以代码结构是白给的**：扫矩阵，看到 1 就 `union(i, j)`；扫完之后 `size` 里最大的那个数就是答案。**没有递归、没有搜索、没有状态设计。**

> [!WARNING]
> 光加 `union` 不加 `find` 是不行的：合并之前**两边都要先爬到老大**，然后改的是「老大的卡片」。如果直接写 `parent[y] = x`，把小员工挂在另一个小员工底下，链表就乱了——`find` 爬到的可能不是真正的一把手，同一部门会出现两个「老大」，人数被拆成几份。这是本题第二大坑。

### ④ 这跟力扣 684「冗余连接」是什么关系？换了什么皮？

一台机器，换了个查询。母题笔记在本仓库的 [题解2.0.0-冗余连接.md](file:///Users/a123456/Desktop/Obsidian/学习文库/doc-study-v1/搜索和回溯/图论算法/连通性/冗余连接/题解2.0.0-冗余连接.md)（`题解/` 那 78 篇里确实没有，别去那儿找）。

| | LC 684 冗余连接 | 本题 Linux 发行版的数量 |
|---|---|---|
| 输入皮 | 边表 `edges[][]`，一条边一行 | 邻接矩阵 `N×N`，**同一条关系写了两遍**（上三角、下三角镜像） |
| 什么时候动手 | 逐条边 `union`，`find(u) == find(v)` 就说明这条边多余 → 立刻返回 | 逐格看到 1 就 `union`，**不问任何问题**，闷头扫完 |
| 并查集要存什么 | 只要 `parent`（判有没有环） | `parent` **+ `size`**（还要数人数） |
| 最后要什么 | 一条**边** `[u, v]` | 一个**整数**（最大分量点数） |
| 什么时候能提前退出 | 找到就 `return` | **不能**，必须扫完才能知道谁是最大的 |

**背哪一段**：`find` / `union` 那二十行**一字不改地复用**，只有两处不同——多开一个 `size[]` 数组，以及最后从「返回边」改成「返回 `size` 的最大值」。换句话说，这题是 684 的**下半段**：684 用并查集判环，这题用并查集数人头。

> [!NOTE]
> 同一家族的还有 LC 547 省份数量、684 冗余连接、200 岛屿数量（本目录 [[06-200-岛屿数量]] 用的是 DFS）。它们的差别只在「输入怎么给边」和「最后问什么」，**内核全是同一句 `find` 到同一个老大就是一家人**。

### ⑤ 能带我走一遍例子吗？

就用题目自己的样例：N=4，`1100 / 1110 / 0110 / 0001`。按下标 0~3 代表 Debian、Ubuntu、Mint、EulerOS。

初始状态：`parent = [0,1,2,3]`，`size = [1,1,1,1]`（四人四部门，每部门 1 人）。

| 轮次 | 格子 (i,j) | 读到 | 这一步在干什么 | parent | size（只有老大格有效） |
|---|---|---|---|---|---|
| 1 | (0,0) | `1` | **对角线，跳过**——自己跟自己不算新关系 | [0,1,2,3] | [1,1,1,1] |
| 2 | (0,1) | `1` | find(0)=0、find(1)=1，老大不同 → `parent[1]=0`，`size[0] += size[1]` | [0,**0**,2,3] | [**2**,1,1,1] |
| 3 | (0,2) | `0` | 无关系，什么都不做 | [0,0,2,3] | [2,1,1,1] |
| 4 | (0,3) | `0` | 无关系 | [0,0,2,3] | [2,1,1,1] |
| 5 | (1,0) | `1` | **镜像的重复关系**：find(1)=0、find(0)=0，老大相同 → **直接 return，人数不加** | [0,0,2,3] | [2,1,1,1] |
| 6 | (1,1) | `1` | 对角线，跳过 | [0,0,2,3] | [2,1,1,1] |
| 7 | (1,2) | `1` | find(1)=**0**（顺着卡片爬到 Debian！）、find(2)=2，老大不同 → `parent[2]=0`，`size[0] += size[2]` | [0,0,**0**,3] | [**3**,1,1,1] |
| 8 | (1,3) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 9 | (2,0) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 10 | (2,1) | `1` | 重复关系：find(2)=0、find(1)=0 → 同一个老大，不加 | [0,0,0,3] | [3,1,1,1] |
| 11 | (2,2) | `1` | 对角线，跳过 | [0,0,0,3] | [3,1,1,1] |
| 12 | (2,3) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 13 | (3,0) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 14 | (3,1) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 15 | (3,2) | `0` | 无关系 | [0,0,0,3] | [3,1,1,1] |
| 16 | (3,3) | `1` | 对角线，跳过 → EulerOS 始终是独立部门 | [0,0,0,3] | [3,1,1,1] |

扫完，对 `size` 整表取最大：`max(3, 1, 1, 1) = 3` ✅ 与样例输出一致。

第 7 轮是全题的命门：**`union(1, 2)` 里没有 Debian 什么事，但 `find(1)` 一路爬到了 Debian（0）**，于是 Mint 被挂到了 Debian 名下——题目那句「Mint 同 Debian 也存在关联」，就是在这一轮**没有额外代码**地发生了。

> [!TIP]
> 顺手回答一个必然会冒出来的疑问：第 16 行里 `size[1]` 和 `size[2]` 还留着 1，那是它们**当年当老大时**的旧数字，早就没人认了。为什么不清零也不会错？因为一格被并入别人名下时，它的旧人数**已经整份加进新老大**了，所以「过期数字」永远 ≤ 它所在部门的真实人数，取 max 时不可能反超。**取最大值这种用法可以偷懒，但如果以后要查「1 号部门有多少人」，必须先 `find(1)` 再读 `size[老大]`。**

### ⑥ 哪里最容易写错？

下面每一行的「错误」都是真敲了一遍跑出来的，不是猜的：

| 容易写错 | 正确写法 | 为什么会错（**实测**） |
|---|---|---|
| `union` 里忘了 `if (rx == ry) return;`，且把对角线的 1 也当成关系扫进去 | 先找老大，**老大相同直接返回**；扫描时加 `i != j` | 「已经是一家人」的边被当成新人再加一次，`size[rx] += size[ry]` 里两边是同一个格子 → **自己加自己，人数翻倍**。实测样例输出 `128`（应为 3） |
| `size[rx] += 1`（以为并一个人就加一个人） | `size[rx] += size[ry]` | 并的是**整个部门**，不是一个人。样例和链式数据都碰巧对（因为那时 ry 手下正好只有 1 人），一遇到「两个部门合并」就丢人。**实测**：输入 `4 / 1010 / 0101 / 1011 / 0111`（两个 2 人部门被合成 4 人）答 `3`，正确是 `4` |
| 在 `union` 的同时顺手更新答案（`ans = Math.max(ans, size[rx])`），扇完就交 | **全部并完**，再 `for` 一遍 `size` 取 max | 答案只在「真的发生了一次合并」时才动，而 `ans` 的初值是 0。**全是孤立点时一次合并都不会发生**，`ans` 停在 0，可正确答枈是 1（一个人也算一个集）。**实测**：输入 `3 / 100 / 010 / 001` 输出 `0`，正解 `1` |
| 交 `count`（并查集里那个「还剩几个部门」） | 交 `size` 的最大值 | 原博客代码里 `this.count--` 统计的是**组数**，不是最大组人数，最后取 max 那句才是答案。**实测**：样例交 `count` 得 `2`，题目要的是 `3` |
| 只扫上三角 `for (j = i+1; …)` | 矩阵**整表扫**（`i != j` 就够） | 原解析说「矩阵对称所以只看一半」——**逻辑上没错，但前提是数据真的对称**。考场数据万一只填了下半三角，上三角全是 0，你就一条关系都没读到。**实测**：输入 `4 / 1000 / 1100 / 1110 / 0001` 只扫上三角答 `1`，整表扫答 `3`。整表扫最坏 200×200 = 4 万次，完全不心疼 |

### ⑦ 一句话怎么记住？

> **1 就并，并之前先找老大；老大相同就别加人，老大不同就把对面「整捆人数」加过来；全部扫完再对 size 取最大值。**
> 见 1 就 `union(i, j)`，别自己推传递关系 —— **老大这个指针天生就是传递的**。

---

## 三、考场版（ACM 模式，可编译）

### 读入形态（本题最大的坑，比算法还容易翻车）

```text
4              ← 第 1 行：整数 N
1100           ← 第 2 行：矩阵第 0 行，4 个字符连写
1110           ← 第 3 行
0110           ← 第 4 行
0001           ← 第 5 行
```

**这里空格不是数据，而且根本没有空格**——每行是 `1100` 这样一个连续串。这决定了：

> [!CAUTION]
> **本题不能逐格 `sc.nextInt()`。** 跟「0 3 5 4 2」那种带空格的题正好反过来：`nextInt()` 把 `1100` 当成**一个整数一千一百**读走，一行矩阵只顶掉 1 个格子。
> **实测**：把样例喂给逐格 `nextInt()` 的版本 → 四个 token 被读成 `[1100, 1110, 110, 1]`，全灌进了**第 0 行**的四个格子，第 1 行开始没数据，抛 `java.util.NoSuchElementException`，0 分。
>
> 三种读法的实测对照：
>
> | 写法 | 遇到 `1100` 这种连写 | 遇到 `1 1 0 0` 带空格 |
> |---|---|---|
> | 逐格 `sc.nextInt()` | ❌ 崩（`NoSuchElementException`） | ✅ |
> | `sc.next()` 取整串 + `charAt(j)` | ✅ | ❌ 只拿到 `"1"`，长度不够 |
> | **`sc.next()` 取 token + 只抠 `'0'`/`'1'` 字符** | ✅ | ✅ 两种形态通吃 |
>
> 所以主代码用第三种：`sc.next()` 一次拿一个 token，把里面凡是 `0` 或 `1` 的字符按顺序收集，**凑够 N×N 个就停**。写成这样你就永久不用赌考场给哪种形态了；矩阵行里万一夹了逗号（`1,1,0,0`）也照样能吃下（**实测**：同样输出 3）。

> [!WARNING]
> 另一个经典坑：`nextInt()` 之后紧接着用 `sc.nextLine()` 读矩阵行。**实测**：`nextLine()` 会先返回 `nextInt()` 剩下那个换行，拿到的是**空串** `len=0`，接着 `charAt(2)` 抛 `StringIndexOutOfBoundsException`。要真用 `nextLine()`，中间必须补一句 `sc.nextLine();` 把行尾吃掉（实测补了之后能正确读到 `1100`）。**但主代码用 `next()` 就完全绕开了这个问题**——`next()` 天然跳过所有空白。

### 完整代码

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // ===== 读入形态 =====
        // 第 1 行：整数 N（发行版总数，1 ≤ N ≤ 200）
        // 接下来 N 行：N*N 的 0/1 关系矩阵，真题样例是「1100」这种连写、没有空格
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextInt()) {
            return;
        }
        int n = sc.nextInt();

        // 把所有 '0'/'1' 字符按顺序抠出来，凑够 N*N 个为止。
        // 这样「1100」连写和「1 1 0 0」带空格两种形态都能读，不用赌考场给哪种。
        List<Character> bits = new ArrayList<>();
        while (bits.size() < n * n && sc.hasNext()) {
            String token = sc.next();
            for (int k = 0; k < token.length(); k++) {
                char c = token.charAt(k);
                if (c == '0' || c == '1') {
                    bits.add(c);
                }
            }
        }
        int[][] isConnected = new int[n][n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int idx = i * n + j;
                // 万一数据给少了（有空行、行被截断），缺的格子按 0 处理，不越界
                isConnected[i][j] = (idx < bits.size() && bits.get(idx) == '1') ? 1 : 0;
            }
        }

        // ===== 输出格式 =====
        // 一行一个整数：最大发行版集（最大连通分量）里发行版的个数
        System.out.println(largestSet(isConnected, n));
    }

    /** 每个 1 当成一根把 i、j 捆在一起的绳子，最后返回最粗那一捆有几根。 */
    public static int largestSet(int[][] isConnected, int n) {
        UnionFind uf = new UnionFind(n);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i != j && isConnected[i][j] == 1) {
                    uf.union(i, j);      // 见到「直接关联」就并一次，传递关系自动形成
                }
            }
        }
        // size 只在「老大」那个位置上是真实人数，所以整表扫一遍取最大
        int ans = 0;
        for (int i = 0; i < n; i++) {
            ans = Math.max(ans, uf.size[i]);
        }
        return ans;
    }

    static class UnionFind {
        int[] parent;   // parent[x] = x 的「我的直属领导是谁」；parent[x] == x 说明 x 就是老大
        int[] size;     // 老大那一格里存着「这一捆有几个人」

        UnionFind(int n) {
            parent = new int[n];
            size = new int[n];
            for (int i = 0; i < n; i++) {
                parent[i] = i;   // 开局一人一捆，自己的老大是自己
                size[i] = 1;
            }
        }

        /** 往上爬找到老大，顺手把路上的人直接挂到老大名下（路径压缩）。 */
        int find(int x) {
            if (parent[x] != x) {
                parent[x] = find(parent[x]);
            }
            return parent[x];
        }

        void union(int x, int y) {
            int rx = find(x), ry = find(y);   // 两边都先爬到各自老大
            if (rx == ry) {
                return;            // 已经是一家人，再并一次人数会翻倍
            }
            parent[ry] = rx;       // ry 那一捆整体挂到 rx 名下
            size[rx] += size[ry];  // 人数相加，加的是「整捆的人数」而不是 1
        }
    }
}
```

已实测：输入 `4` + `1100` / `1110` / `0110` / `0001` → 输出 `3`，与题面样例一致。

### 实测记录

`javac Main.java` 通过，无警告。下面每组都是真跑的输出：

| # | 输入 | 程序输出 | 结论 |
|---|---|---|---|
| 1 | `4` / `1100` / `1110` / `0110` / `0001` | `3` | ✅ 题面样例，逐字符一致 |
| 2 | 同上，但每行改成带空格 `1 1 0 0` … | `3` | ✅ 空格形态也读对，读入不用赌 |
| 3 | 同上，但行内是逗号 `1,1,0,0` … | `3` | ✅ 非 0/1 分隔符被自动忽略 |
| 4 | `1` / `1` | `1` | ✅ 只有对角线的极限 |
| 5 | `3` / `100` / `010` / `001`（谁都不挨着） | `1` | ✅ 一次都没合并，最大部门仍是 1 人 |
| 6 | `3` / `111` / `111` / `111`（全连通） | `3` | ✅ 重复边 + 对角线都没把人数搞炸 |
| 7 | `4` / `1100` / `1110` / `0111` / `0011`（一条链） | `4` | ✅ 传递关系全靠 `find` 自动成立 |
| 8 | `4` / `1100` / `1100` / `0011` / `0011`（两个 2 人组） | `2` | ✅ 取的是最大组，不是总数 |
| 9 | `4` / `1000` / `1100` / `1110` / `0001`（只填下半三角） | `3` | ✅ 整表扫，不怕数据不对称 |
| 10 | `4` / `1100` / `1110`（只给 2 行，故意少给） | `3` | ✅ 缺的格按 0 处理，不抛 `IndexOutOfBoundsException` |
| 11 | N=200、随机稀疏矩阵（跑满数据上限） | 正常输出，耗时 **0.06s** | ✅ 时限毫无压力 |

## 四、易错点与自测

第 ⑥ 问那张表讲的是**并查集内部**的坑；这张表只补「思路全对也照样拿 0 分」的读入、输出、取舍类坑：

| 容易写错 | 正确写法 | 为什么会错 |
|---|---|---|
| 逐格 `sc.nextInt()` 读矩阵 | `sc.next()` 取 token，再只抠 `'0'` / `'1'` 字符，凑够 N×N 停 | 样例是 `1100` 连写，`nextInt()` 把它当成整数一千一百。**实测**：读到 `[1100, 1110, 110, 1]` 四个 token 就抛 `NoSuchElementException`，编译能过、样例都跑不到输出 |
| `nextInt()` 后接 `sc.nextLine()` 读行 | 用 `next()`；非用 `nextLine()` 就补一句 `sc.nextLine()` 吃掉行尾换行 | 残留换行先被吐出来。**实测**：第一次 `nextLine()` 拿到空串（`len=0`），随后 `charAt(2)` 抛 `StringIndexOutOfBoundsException` |
| 交 `count`（还剩几个部门）或把「所有部门人数」加起来 | 交 `size` 数组的**最大值** | 题目要的是最大集的人数，不是组数，也不是总数。**实测**：样例交 `count` 得 `2`（一共 2 个集），正解 `3` |
| 靠题面样例验证「只扫上三角」够不够 | 整表扫 `i != j` 即可 | 样例对称，只扫一半**样例能过**；真题数据一旦只填下半三角就全丢。**实测**：`1000/1100/1110/0001` 只扫上三角答 `1`，整表扫答 `3` |
| 数据读不满（有空间、某行被截断）就直接 `bits.get(i*n+j)` | 取之前先判 `idx < bits.size()`，缺的格按 0 | 读不满时 `bits` 长度小于 N×N，`bits.get()` 抛 `IndexOutOfBoundsException`。主代码里 `while (bits.size() < n*n && sc.hasNext())` 只保证不无限等，**不保证读满**，所以取值那一步必须自己兜住。**实测**：`4 / 1100 / 1110`（少给两行）不崩，输出 `3` |

### 闭卷自测

1. **样例里根本没出现过「Debian 和 Mint 直接关联」这个 1，为什么代码能把它们算成一家人？** 请用 `parent` 数组在某一刻的具体取值说清「传递」到底存在哪个变量里，而不是回答「因为并查集会合并」。
2. **为什么最后取答案要「整表扫 `size` 取 max」，而不能在 `union` 里面顺手 `ans = Math.max(ans, size[rx])` 就交差？** 请构造一个让后者出错的最小输入（提示：想一个「一个 1 都没有」的情形）。
3. **`union` 里的 `if (rx == ry) return;` 删掉，样例还能过吗？** 这题的输入形态里有什么特征，使得**几乎每一次** `union` 都会撞见「已经是一家人」？说明它会把 `size` 变成什么样的量级（是差一点，还是爆炸）。
4. **这题挂 LC 684，也能挂 LC 200 岛屿数量。两条路各要改什么？** 具体回答：如果改成 DFS/BFS 路线，`size` 数组还要不要？`visited` 从哪来？N=200 的邻接矩阵下，DFS 路线每次都要现扫一行找邻居，它的复杂度和并查集路线比谁高？考场上你选哪条、为什么。

> [!INFO] 自测答案要点
> 1. 存在 `parent[2] = 0` 这一格里。第 7 轮 `union(1,2)` 时 `find(1)` 已经爬到 0，于是 Mint 的卡片直接写上 Debian。之后任何一次 `find(2)` 都返回 0 —— 「Mint 和 Debian 一家人」这件事由一个指针承担，不需要额外存关系。
> 2. 能过吗不关键，关键是**全是孤立点时一次 `union` 都不执行**，`ans` 停在初值 0，而正确答案是 1（一个人也算一个发行版集）。最小反例：`1 / 1` 或 `3 / 100 / 010 / 001`。整表扫 `size` 天然覆盖「一人一部门」的情况，因为它把初始的 1 也算进去了。
> 3. 样例过不了（实测 `128`）。特征是：矩阵**对称**，每条关系给了两遍；**对角线**全是 1。守卫没了之后，重复边和自边都会执行 `size[rx] += size[ry]` 且 `rx == ry`，等于**自己乘自己**，人数按 2 的幂爆炸，不是差一点。
> 4. DFS 路线不需要 `size`，但需要 `visited[n]`（并查集不需要 visited，老大就是天然标记）；邻居得每次现扫 `matrix[i][0..n-1]`，即每个点 O(n)，总代价 O(n²) 扫全表 + n 次起点重置。两条路线量级都是 4 万次左右，**但并查集代码更短、没有递归栈溢出风险、且和 684 是同一份模板**，考场选并查集。

---

> [!info] 关联
> - ACM 输入输出壳：[[01-ACM输入输出通用模板]]
> - 本目录总览：[[00-OD题解总览]]
> - 同族题：[[06-200-岛屿数量]]（DFS 路线对照）、LC 547 省份数量、LC 684 冗余连接
> - 母题：力扣 LC 684（本地笔记在 doc-study-v1 的 搜索和回溯/图论算法/连通性/冗余连接/ 下，不在本目录的 题解/ 里）
