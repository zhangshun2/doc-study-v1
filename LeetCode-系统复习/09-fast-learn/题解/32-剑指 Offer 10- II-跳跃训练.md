---
leetcodeId: 剑指 Offer 10- II
titleCn: "跳跃训练"
difficulty: "简单"
slug: qing-wa-tiao-tai-jie-wen-ti-lcof
order: 32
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


# 32 · 剑指 Offer 10- II. 跳跃训练 / 跳跃训练

## 题干

今天的有氧运动训练内容是在一个长条形的平台上跳跃。平台有 num 个小格子，每次可以选择跳 一个格子 或者 两个格子。请返回在训练过程中，学员们共有多少种不同的跳跃方式。

### 示例

**示例 1**

```text
输入：n = 2
输出：2
```

**示例 2**

```text
输入：n = 5
输出：8
```

### 提示（标签 & 数据范围）

- **标签**：动态规划 / 斐波那契 / 取模
- `0 <= n <= 100`

> [!abstract] 30 秒速览（先背这一段）
> - **记忆钩子**：只能跳一或二，答案就是斐波那契
> - 主解法：双变量滚动斐波那契
> - 时间 **O(n)**　空间 **O(1)**
> - 定位：C层、Hot100外 ｜ 华为考频 4 ｜ OD 覆盖 —
> - 原题：<https://leetcode.cn/problems/qing-wa-tiao-tai-jie-wen-ti-lcof/>

> [!note] 一句话思路
> 最后一步只有两种来源：从 n-1 跨 1 级，或从 n-2 跨 2 级，所以方案数 f(n)=f(n-1)+f(n-2)，就是斐波那契；只需留住前两项，边加边取模。

> [!tip] 识别信号（看到这些特征就选它）
> - 每次只能走 1 步或 2 步，问「到第 n 级共有多少种走法」——结尾只有两种来源，直接写 f(n)=f(n-1)+f(n-2)。
> - 答案要求对 1e9+7 取模——说明数字会撑爆 int，每做一次加法就要立刻取模，别攒到最后。
> - 只要总数、不要具体路径，且 n 可能远大于 100——用两个变量滚动，别开 dp 数组、更别写递归。

## 答案

```java
class Solution {
    public int trainWays(int num) {
        int mod = 1000000007;

        // 地基：跳 0 级也算 1 种（原地不动），跳 1 级也只有 1 种
        // prevTwo 记 f(step-2)，prevOne 记 f(step-1)
        int prevTwo = 1;
        int prevOne = 1;

        // 从第 2 级往上推：最后一步要么跨 1 级，要么跨 2 级
        for (int step = 2; step <= num; step++) {
            // 两种来源相加，就是到这一级的全部走法
            int current = (prevOne + prevTwo) % mod;

            // 窗口右移：prevTwo 接住旧的 prevOne，prevOne 接住新算出的 current
            prevTwo = prevOne;
            prevOne = current;
        }

        // num 为 0 或 1 时循环没进，prevOne 仍是 1，正好是答案
        return prevOne;
    }
}
```

### 代码执行流程（按顺序念一遍）

1. 先把地基摆好：prevTwo = 1 代表 f(0)，prevOne = 1 代表 f(1)。
2. 进入 step = 2 的循环，算出 current = prevOne + prevTwo = 2，这就是 f(2)。
3. 马上对 1e9+7 取模，保证 current 始终小于 mod，后面相加不会溢出。
4. 把 prevTwo 换成旧的 prevOne（相当于丢掉最老的那一项 f(step-2)）。
5. 把 prevOne 换成刚算出的 current，两个变量的窗口整体右移一级。
6. step 一直加到 num 结束，此时 prevOne 就是 f(num)；若 num 是 0 或 1，循环一次没走，直接返回 1。

## 数据量与算法分析

### 1. 数据范围决定了什么

n ≤ 100，规模极小：裸递归要 2^100≈1.3×10^30 次调用，完全不可行；O(n^2)=10^4 都毫无压力；O(n) 递推就是标准解。题目额外要求对 1e9+7 取模，说明真实数据大概率不止 100（可能 10^5），所以不要打 O(n) 的数组，两个变量滚动即可。主解法时间 O(n)：全部花在 `for (step = 2; step <= num; step++)` 这一层单循环上，循环体是常数次加法加一次取模；空间 O(1)：只有 prevTwo、prevOne、current 三个 int。只有当 n 放大到 10^9 时，才需要换成矩阵快速幂 O(log n)，本题用不到。

### 2. 算法是怎么被逼出来的

最笨：直接递归 f(n)=f(n-1)+f(n-2)，f(0)=f(1)=1。调用次数约 2×F(n)，n=40 时约 2×10^8 次，已经接近 1 秒；n=100 时约 10^21 次，永远跑不完。重复在哪：算 f(n-1) 时把整棵 f(n-2) 子树算了一遍，回头再算 f(n-2) 又原样算一遍。第二步记忆化：开数组存下每个 f(i)，重复子树被砍掉，时间降到 O(n)，空间 O(n)。第三步看依赖关系：f(i) 只用到前两项，数组里另外 n-2 个值纯属占位，于是改成两个变量滚动，空间降到 O(1)。最后补一句每步取模：斐波那契第 47 项已是 2.97×10^9，超过 int 上限 2.147×10^9，不取模就会溢出成负数。

### 3. 关键决策点

| 决策点 | 选择 | 理由 |
|---|---|---|
| 两个变量滚动，不开 dp 数组 | 本题 n≤100 开数组也能过，但滚动只多两行、空间 O(1)，n 换成 10^5 也不用改代码。 |  |
| 取模用 % mod，不写 if 减法 | 两项都小于 mod，和最大 2×10^9+12，仍小于 int 上限 2147483647，不会溢出，而 % 一眼能懂。 |  |
| 不特判 num==0 和 num==1 | 初值同为 1，循环自然不执行、直接返回 1，少两个分支更好背；0 级算一种的含义写在注释里。 |  |
| 用 for 递推，不用递归加记忆化 | 同样 O(n)，但没有递归栈、没有数组，闭卷默写时不会漏 base case 或写错下标。 |  |

### 4. 复杂度对比

| 解法 | 时间 | 空间 | 说明 |
|---|---|---|---|
| 暴力递归 | 时间 O(2^n)：递归树每层分两支，n=40 就约 2×10^8 次调用；空间 O(n) 递归栈。 |  |  |
| 记忆化 / 数组 DP | 时间 O(n)，空间 O(n)：每个 f(i) 只算一次，但要把 n+1 项全部存下来。 |  |  |
| 主解法（双变量滚动） | 时间 O(n)，全花在 step 从 2 到 num 的单层循环上；空间 O(1)，只有 prevTwo、prevOne、current 三个 int。 |  |  |

### 5. 易错点

| 容易写错 | 正确写法 | 为什么会错 |
|---|---|---|
| int prevTwo = 0; int prevOne = 1;  // 把 f(0) 当成 0 | int prevTwo = 1; int prevOne = 1; | 题目规定跳 0 级也算 1 种（原地不动）。写成 0 后，n=2 会算成 1，和示例的 2 直接对不上。 |
| int current = prevOne + prevTwo;  // 循环里不取模 | int current = (prevOne + prevTwo) % mod; | 斐波那契第 47 项就是 2.97×10^9，超过 int 上限 2.147×10^9，不取模会溢出成负数，后面全错。 |
| prevOne = current; prevTwo = prevOne;  // 更新顺序反了 | prevTwo = prevOne; prevOne = current; | 先改 prevOne，prevTwo 拿到的就是新值，两个变量变成同一个数，递推退化成 f(n)=2×f(n-1)。 |
| for (...) { return current; }  // 在循环里就返回 | 循环结束后 return prevOne; | 循环里返回只算了第一步，n=5 会返回 2；改成返回 prevTwo 又少推一级，n=2 会返回 1。prevOne 才是刚算出的最高项。 |

## 记忆与自测

### 闭卷自测（遮住上文，逐条答）

1. 为什么 f(0) 必须等于 1？如果把它当 0，n=2 的输出会变成几，和示例差在哪？
2. 循环体里去掉 % mod，n 最小到多少就会溢出？溢出后的返回值为什么可能是负数？
3. 拿 n=2 手推一遍两个变量的值，说明为什么循环结束要返回 prevOne 而不是 prevTwo。
4. 把规则改成每次可跳 1、2、3 级，递推式和滚动变量要改成什么样？初值需要几个？
5. 如果 n=10^9，这份 O(n) 代码会发生什么？应该换成什么方法，复杂度变成多少？

### 变形与迁移

① 爬楼梯（LC 70）：同样每次 1 或 2 步，只是不取模、也没有 n=0 的基准，代码几乎照抄。② 三步问题（面试题 08.01）：每次可跳 1/2/3 级 → f(n)=f(n-1)+f(n-2)+f(n-3)，滚动三个变量、两个初值要补到三项。③ 矩形覆盖（2×n 用 1×2 骨牌铺满）：识别信号是「最后一块要么竖放占 1 列，要么两块横放占 2 列」，方案数仍是斐波那契。④ 第 N 个泰波那契数（LC 1137）：同款「只保留前几项」的滚动写法，注意初值顺序。识别信号统一为：结尾只有固定几种落点、问方案总数。

---

> [!info] 关联
> - 总题单：[[05-总题单]]
> - 来源层：C层、Hot100外
