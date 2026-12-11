<style>
:root { color-scheme: dark; }
html, body, .markdown-preview-view, .markdown-source-view, .markdown-rendered,
main, article, #app-container { background: #000 !important; color: #eaeaea !important; }
.markdown-rendered h1, .markdown-rendered h2, .markdown-rendered strong,
.markdown-rendered th { color: #fff !important; }
.markdown-rendered h2 { color: #ffd479 !important; }
.markdown-rendered code { background: #141414 !important; color: #ffd479 !important; }
.markdown-rendered pre { background: #0d0d0d !important; }
.markdown-rendered pre code { color: #ddd !important; }
.markdown-rendered blockquote {
  border-left: 3px solid #ffd479; background: #0a0a0a; color: #ffd479; padding: .5em .9em;
}
.markdown-rendered table { border-collapse: collapse; }
.markdown-rendered th { background: #101010 !important; }
.markdown-rendered th, .markdown-rendered td {
  border: 1px solid #2b2b2b !important; padding: 5px 10px;
}
.markdown-rendered tbody tr:nth-child(even) td { background: #080808 !important; }
.markdown-rendered hr { border-color: #262626; }
@media print {
  @page { margin: 11mm 12mm; }
  html, body, .markdown-rendered {
    background: #000 !important; color: #eaeaea !important;
    -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;
  }
  .markdown-rendered pre, .markdown-rendered blockquote { page-break-inside: avoid; }
  .markdown-rendered h2 { page-break-after: avoid; }
}
</style>

# OD B 组 27 题 · 最优时间复杂度版

> 每道题给**时间复杂度最优的那一版**；若速记版本身已经最优，则直接沿用它并标注「已最优」。两版代码都逐题编译 + 跑用例验证过。

- 共 **27 题**。
- 每张卡片 = 题干 + 示例表 + 一句话记住 + Java + 复杂度 + 三个必背点 + 边界 + OD 换皮场景。
- 全部代码用 `javac` 编译并跑过自测用例，可直接照抄。

## 目录

| 序 | 题号 | 题目 | 难度 | 华为考频 | OD 换皮 |
|---|---|---|---|---|---|
| 1 | 20 | 有效的括号 | 简单 | 16 | 1 |
| 2 | 15 | 三数之和 | 中等 | 13 | 1 |
| 3 | 5 | 最长回文子串 | 中等 | 9 | 1 |
| 4 | 53 | 最大子数组和 | 中等 | 7 | 1 |
| 5 | 322 | 零钱兑换 | 中等 | 7 | 1 |
| 6 | 45 | 跳跃游戏 II | 中等 | 5 | 1 |
| 7 | 300 | 最长递增子序列 | 中等 | 5 | 1 |
| 8 | 54 | 螺旋矩阵 | 中等 | 4 | 1 |
| 9 | 70 | 爬楼梯 | 简单 | 3 | 1 |
| 10 | 94 | 二叉树的中序遍历 | 简单 | 3 | 1 |
| 11 | 75 | 颜色分类 | 中等 | 3 | 1 |
| 12 | 105 | 从前序与中序遍历序列构造二叉树 | 中等 | 3 | 1 |
| 13 | 128 | 最长连续序列 | 中等 | 2 | 1 |
| 14 | 76 | 最小覆盖子串 | 困难 | 2 | 1 |
| 15 | 124 | 二叉树中的最大路径和 | 困难 | 2 | 1 |
| 16 | 51 | N 皇后 | 困难 | 2 | 1 |
| 17 | 101 | 对称二叉树 | 简单 | 1 | 1 |
| 18 | 104 | 二叉树的最大深度 | 简单 | 1 | 1 |
| 19 | 79 | 单词搜索 | 中等 | 1 | 1 |
| 20 | 62 | 不同路径 | 中等 | 1 | 1 |
| 21 | 236 | 二叉树的最近公共祖先 | 中等 | 1 | 1 |
| 22 | 148 | 排序链表 | 中等 | 1 | 1 |
| 23 | 189 | 轮转数组 | 中等 | — | 1 |
| 24 | 142 | 环形链表 II | 中等 | — | 1 |
| 25 | 41 | 缺失的第一个正数 | 困难 | — | 1 |
| 26 | 543 | 二叉树的直径 | 简单 | — | 1 |
| 27 | 295 | 数据流的中位数 | 困难 | — | 1 |


---

# 20 · 有效的括号

`简单` · 栈 / 括号匹配 / 字符串 ｜ 华为考频 **16** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 题目

只含 `()[]{}` 的字符串，判断括号是否**有效**：左括号必须用同类型右括号、按正确顺序闭合。

| 输入 | 输出 |
|---|---|
| `"()"` | `true` |
| `"()[]{}"` | `true` |
| `"(]"` | `false` |
| `"([)]"` | `false`（交叉闭合非法） |

约束：`1 <= s.length <= 10^4`，`s` 仅由 `()[]{}` 组成

## 一句话记住

> 栈里只存**左括号**；遇到右括号就弹出栈顶配对，配不上或栈空直接 false；最后栈必须空。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public boolean isValid(String s) {
        Deque<Character> st = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                st.push(c);
            } else {
                char open = c == ')' ? '(' : c == ']' ? '[' : '{';
                if (st.isEmpty() || st.pop() != open) return false;
            }
        }
        return st.isEmpty();
    }
}
```

复杂度：时间 `O(n)`，空间 `O(n)`

## 三个必背点

1. 右括号转左括号用**三元链** `c == ')' ? '(' : c == ']' ? '[' : '{'`，别建 Map。
2. 先判 `st.isEmpty()` 再 `pop`，顺序反了会 NoSuchElementException。
3. 返回条件是 `st.isEmpty()`，不是 true：`"("` 要返回 false。

## 边界

空串按题意不会出现（n≥1）；右括号开头、只剩左括号是两个必测边界。

## OD 里长什么样

OD 映射覆盖 1 道真题：**消消乐-能量对撞**（100分，07-29 期）。（华为考频 16、小米考频 5）括号匹配的栈模板，OD 模拟类里「成对消去」动作（消消乐同款）都靠它。


---

# 15 · 三数之和

`中等` · 排序 / 双指针 / 去重 ｜ 华为考频 **13** ｜ 小米考频 **10** ｜ OD 换皮 **1** 道

## 题目

在 `nums` 中找所有**和为 0** 的三元组，答案里**不能有重复三元组**。

| 输入 | 输出 |
|---|---|
| `[-1,0,1,2,-1,-4]` | `[[-1,-1,2],[-1,0,1]]` |
| `[0,1,1]` | `[]` |
| `[0,0,0]` | `[[0,0,0]]` |

约束：`3 <= n <= 3000`，`-10^5 <= nums[i] <= 10^5`

## 一句话记住

> 排序后固定 `i`，剩下两数用**双指针**夹逼；三层去重：`i` 跳过同值、找到答案后 `lo/hi` 跳过同值。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (nums[i] > 0) break;
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int lo = i + 1, hi = nums.length - 1;
            while (lo < hi) {
                int sum = nums[i] + nums[lo] + nums[hi];
                if (sum == 0) {
                    res.add(Arrays.asList(nums[i], nums[lo], nums[hi]));
                    while (lo < hi && nums[lo] == nums[lo + 1]) lo++;
                    while (lo < hi && nums[hi] == nums[hi - 1]) hi--;
                    lo++;
                    hi--;
                } else if (sum < 0) {
                    lo++;
                } else {
                    hi--;
                }
            }
        }
        return res;
    }
}
```

复杂度：时间 `O(n²)`，空间 `O(log n)`（排序栈）

## 三个必背点

1. `nums[i] > 0` 直接 break：排序后最小的都大于 0，三数和不可能为 0。
2. `i` 的去重是和 **nums[i-1]** 比（跳过已做过的起点）；`lo/hi` 的去重是和**下一个待选值**比。
3. 找到一组答案后 `lo++` 和 `hi--` **都要走**，只走一边会漏或重。

## 边界

全 0 数组只出一组；答案不允许重复三元组，所以去重一步都不能省。

## OD 里长什么样

OD 映射覆盖 1 道真题：**奇偶三数之和**（100分，07-01 期）。（华为考频 13、小米考频 10）排序+双指针+三层去重，是「和为定值的 k 元组」一族的标准答案。


---

# 5 · 最长回文子串

`中等` · 中心扩展 / 回文 / Manacher ｜ 华为考频 **9** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 题目

返回 `s` 中**最长的回文子串**（连续）。

| 输入 | 输出 |
|---|---|
| `"babad"` | `"bab"`（`"aba"` 也算对） |
| `"cbbd"` | `"bb"`（偶数长） |
| `"a"` | `"a"` |

约束：`1 <= s.length <= 1000`，`s` 仅由数字和英文字母组成

## 一句话记住

> **Manacher**：插 `#` 把奇偶统一，`p[i]` = 以 i 为中心的回文半径；利用已算过的镜像 `p[2c-i]` 跳过重复比较，均摊 `O(n)`。

## Java（最优时间复杂度）

```java
class Solution {
    public String longestPalindrome(String s) {
        int n = s.length();
        int[] p = new int[2 * n + 1];
        StringBuilder t = new StringBuilder("^");
        for (char c : s.toCharArray()) t.append('#').append(c);
        t.append('#').append('$');
        int center = 0, right = 0;
        for (int i = 1; i <= 2 * n; i++) {
            p[i] = i < right ? Math.min(right - i, p[2 * center - i]) : 0;
            while (t.charAt(i + p[i] + 1) == t.charAt(i - p[i] - 1)) p[i]++;
            if (i + p[i] > right) {
                center = i;
                right = i + p[i];
            }
        }
        int best = 0, ci = 0;
        for (int i = 1; i <= 2 * n; i++) {
            if (p[i] > best) {
                best = p[i];
                ci = i;
            }
        }
        int start = (ci - best) / 2;
        return s.substring(start, start + best);
    }
}
```

复杂度：时间 `O(n)`，空间 `O(n)`

## 三个必背点

1. 中心有两种：奇中心 `(c,c)`、偶中心 `(c,c+1)`，用一个 `dd ∈ {0,1}` 循环搞定。
2. 记录答案要在**扩展循环内**更新（每次扩成功都比较），不是扩完再算。
3. Manacher 还原起点：`start = (ci - best) / 2`，长度就是 `best`。

## 边界

偶数长回文靠 `dd=1` 中心覆盖；全同串答案就是整串；`"ac"` 返回第一个字符。

## OD 里长什么样

OD 映射覆盖 1 道真题：**字符串回文判断**（100分，08-26 期）。（华为考频 9、小米考频 5）中心扩展两行循环；面试追问 O(n) 再上 Manacher。


---

# 53 · 最大子数组和

`中等` · Kadane / 动态规划 / 子数组 ｜ 华为考频 **7** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 题目

返回**和最大**的连续子数组的和（子数组至少含一个元素）。

| 输入 | 输出 |
|---|---|
| `[-2,1,-3,4,-1,2,1,-5,4]` | `6`（`[4,-1,2,1]`） |
| `[1]` | `1` |
| `[5,4,-1,7,8]` | `23`（全要） |

约束：`1 <= n <= 10^5`，`-10^4 <= nums[i] <= 10^4`

## 一句话记住

> **Kadane**：`cur` = 以 i 结尾的最大子数组和；旧 `cur` 是负贡献就扔掉从 `nums[i]` 重新起头。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int maxSubArray(int[] nums) {
        int best = nums[0], cur = nums[0];
        for (int i = 1; i < nums.length; i++) {
            cur = Math.max(nums[i], cur + nums[i]);
            best = Math.max(best, cur);
        }
        return best;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. 初值用 `nums[0]` 不是 0：全负数组答案也是负数，用 0 会错。
2. `cur` 的转移是 `max(nums[i], cur + nums[i])`：**二选一**，不是加完再和 0 比。
3. `best` 每步都更新，别只在循环结束取 `cur`。

## 边界

全负数组返回最大的那个负数；子数组至少含一个元素（不能空）。

## OD 里长什么样

OD 映射覆盖 1 道真题：**收集灵草**（200分，07-01 期）。（华为考频 7、小米考频 4）Kadane 是子数组族的根：560/713/1004 全是它的变形。


---

# 322 · 零钱兑换

`中等` · 完全背包 / 最少枚数 / DP ｜ 华为考频 **7** ｜ OD 换皮 **1** 道

## 题目

硬币面额 `coins`（无限个），凑出 `amount` 的**最少硬币枚数**；凑不出返回 `-1`。

| 输入 | 输出 |
|---|---|
| `coins = [1,2,5], amount = 11` | `3`（5+5+1） |
| `coins = [2], amount = 3` | `-1` |
| `coins = [1], amount = 0` | `0` |

约束：`1 <= coins.length <= 12`，`1 <= coins[i] <= 2^31-1`，`0 <= amount <= 10^4`

## 一句话记住

> `dp[i]` = 凑出 i 的**最少枚数**；每个金额试所有硬币取最小；初值设 `amount+1` 当「无穷大」。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        for (int i = 1; i <= amount; i++) {
            for (int c : coins) {
                if (c <= i && dp[i - c] + 1 < dp[i]) {
                    dp[i] = dp[i - c] + 1;
                }
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
}
```

复杂度：时间 `O(amount × n)`，空间 `O(amount)`

## 三个必背点

1. 「无穷大」用 `amount + 1`：任何合法答案枚数都不会超过 amount，最后用 `> amount` 判 -1。
2. `dp[0] = 0` 是唯一的合法起点，别填 1。
3. 这是**最少枚数**（min + 1），和 518 的**组合数**（累加）转移完全不同，别混。

## 边界

amount = 0 返回 0；凑不出返回 -1 而不是 0；硬币面额 ≥1 不会死循环。

## OD 里长什么样

OD 映射覆盖 1 道真题：**多模型版本的最优调度**（200分，05-20 期）。（华为考频 7）「最少枚数」= min 转移；和 518「组合数」= 累加转移，是一对镜像。


---

# 45 · 跳跃游戏 II

`中等` · 贪心 / 跳跃 / 边界分批 ｜ 华为考频 **5** ｜ OD 换皮 **1** 道

## 题目

`nums[i]` 表示在 i 最多能跳几步，求跳到最后一个位置的**最少跳跃次数**（保证可达）。

| 输入 | 输出 |
|---|---|
| `[2,3,1,1,4]` | `2`（2→3→4） |
| `[2,3,0,1,4]` | `2` |
| `[0]` | `0` |

约束：`1 <= n <= 10^4`，`0 <= nums[i] <= 1000`，保证能到终点

## 一句话记住

> 贪心按「**这一跳能到的边界**」分批：走到边界 `curEnd` 时必须起跳，跳数 +1，新边界换成期间探到的最远 `farthest`。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int jump(int[] nums) {
        int jumps = 0, curEnd = 0, farthest = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            farthest = Math.max(farthest, i + nums[i]);
            if (i == curEnd) {
                jumps++;
                curEnd = farthest;
            }
        }
        return jumps;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. 循环只到 `n-2`（`i < length-1`）：站在最后一格不需要再跳。
2. `jumps++` 的时机是 `i == curEnd`，不是 `i == farthest`。
3. 题目保证能到终点，所以不用处理 `farthest == i` 的卡死情况。

## 边界

n=1 返回 0；`nums[i]=0` 的坑由「保证可达」兜住；边界更新必须在 jumps++ 同一拍完成。

## OD 里长什么样

OD 映射覆盖 1 道真题：**直线冲刺**（100分，08-23 期）。（华为考频 5）贪心分批：走到当前边界才跳，跳数+1、边界换成最远探测值。


---

# 300 · 最长递增子序列

`中等` · LIS / 二分 / 耐心排序 ｜ 华为考频 **5** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

返回**最长严格递增子序列**的长度（不要求连续）。

| 输入 | 输出 |
|---|---|
| `[10,9,2,5,3,7,101,18]` | `4`（`[2,3,7,101]`） |
| `[0,1,0,3,2,3]` | `4` |
| `[7,7,7,7]` | `1`（严格递增） |

约束：`1 <= n <= 2500`，`-10^4 <= nums[i] <= 10^4`

## 一句话记住

> **耐心排序**：`tails[k]` = 长度为 k+1 的递增子序列的**最小结尾**；它单调递增，所以新元素用二分找第一个 ≥ 它的位置替换，找不到就追加。

## Java（最优时间复杂度）

```java
class Solution {
    public int lengthOfLIS(int[] nums) {
        List<Integer> tails = new ArrayList<>();
        for (int x : nums) {
            int lo = 0, hi = tails.size();
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails.get(mid) < x) lo = mid + 1;
                else hi = mid;
            }
            if (lo == tails.size()) tails.add(x);
            else tails.set(lo, x);
        }
        return tails.size();
    }
}
```

复杂度：时间 `O(n log n)`，空间 `O(n)`

## 三个必背点

1. 是**严格递增**：接的条件 `nums[j] < nums[i]`、二分里 `tails[mid] < x` 都用 `<` 不用 `<=`。
2. 二分版返回的是 `tails.size()`，**tails 本身不是答案序列**，只是长度对。
3. `dp` 初值全 1（每个元素自己就是长度 1 的子序列）。

## 边界

全同数组答案是 1；递减数组答案也是 1；子序列不要求连续。

## OD 里长什么样

OD 映射覆盖 1 道真题：**最小请求间隔限流策略**（100分，05-24 期）。（华为考频 5、小米考频 1）tails 数组单调递增是二分的合法性来源；返回 size 不是 tails 内容。


---

# 54 · 螺旋矩阵

`中等` · 模拟 / 边界收缩 / 矩阵 ｜ 华为考频 **4** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 题目

按**顺时针螺旋**顺序返回 m×n 矩阵的所有元素。

| 输入 | 输出 |
|---|---|
| `[[1,2,3],[4,5,6],[7,8,9]]` | `[1,2,3,6,9,8,7,4,5]` |
| `[[1,2,3,4],[5,6,7,8],[9,10,11,12]]` | `[1,2,3,4,8,12,11,10,9,5,6,7]` |

约束：`1 <= m, n <= 10`，`-100 <= matrix[i][j] <= 100`

## 一句话记住

> 四个边界 `top/bottom/left/right` 围成一圈，按「右→下→左→上」剥洋葱；**走完一条边立刻收缩对应边界**，后两条边要先检查边界还活着。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> res = new ArrayList<>();
        int top = 0, bottom = matrix.length - 1, left = 0, right = matrix[0].length - 1;
        while (top <= bottom && left <= right) {
            for (int j = left; j <= right; j++) res.add(matrix[top][j]);
            top++;
            for (int i = top; i <= bottom; i++) res.add(matrix[i][right]);
            right--;
            if (top <= bottom) {
                for (int j = right; j >= left; j--) res.add(matrix[bottom][j]);
                bottom--;
            }
            if (left <= right) {
                for (int i = bottom; i >= top; i--) res.add(matrix[i][left]);
                left++;
            }
        }
        return res;
    }
}
```

复杂度：时间 `O(mn)`，空间 `O(1)`（不计结果）

## 三个必背点

1. 收缩顺序固定：走完上边 `top++`、走完右边 `right--`、走完下边 `bottom--`、走完左边 `left++`。
2. **第三、四条边必须再判一次** `top <= bottom` / `left <= right`，单行单列矩阵否则会重复加。
3. 循环条件是 `top <= bottom && left <= right`，两个都要。

## 边界

单行、单列、单格矩阵靠两个 if 兜住；m×n 不一定方阵。

## OD 里长什么样

OD 映射覆盖 1 道真题：**矩阵螺旋遍历与二进制特征**（100分，09-16 期）。（华为考频 4、小米考频 3）四边界剥洋葱；后两条边多判一次边界，单行单列才不重。


---

# 70 · 爬楼梯

`简单` · 斐波那契 / 滚动变量 / DP 入门 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 题目

每次爬 1 或 2 阶，求爬到第 n 阶的**方法总数**。

| 输入 | 输出 |
|---|---|
| `n = 2` | `2` |
| `n = 3` | `3` |
| `n = 45` | `1836311903` |

约束：`1 <= n <= 45`（**不取模**，int 刚好装下）

## 一句话记住

> 斐波那契：到第 i 阶 = 到 i-1 阶（迈 1 步）+ 到 i-2 阶（迈 2 步）；两个滚动变量推到 n。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int climbStairs(int n) {
        int a = 1, b = 1;
        for (int i = 2; i <= n; i++) {
            int c = a + b;
            a = b;
            b = c;
        }
        return b;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. 初值 `a = b = 1`：`f(0)=1, f(1)=1`，和青蛙跳台阶同款（但那题要取模，这题不用）。
2. n 最大 45，`f(45)` 约 18 亿，int 刚好装下，**不需要 long 也不需要取模**。
3. 循环从 2 开始，n<2 直接返回 b。

## 边界

n=1 返回 1；和「剑指 10-II」唯一区别是**不取模**，别背串。

## OD 里长什么样

OD 映射覆盖 1 道真题：**少儿爬山闯关积分游戏**（100分，09-06 期）。（华为考频 3、小米考频 2）和青蛙跳台阶同递推、不同取模，别背串。


---

# 94 · 二叉树的中序遍历

`简单` · 二叉树 / 中序 / 迭代栈 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 题目

返回二叉树的**中序遍历**（左-根-右）。

| 输入 | 输出 |
|---|---|
| `[1,null,2,3]` | `[1,3,2]` |
| `[]` | `[]` |
| `[1]` | `[1]` |

约束：节点数 `∈ [0,100]`，`-100 <= Node.val <= 100`

## 一句话记住

> 迭代中序：**一路向左压栈**，压不动了就弹一个、记值、转去它的右子树，循环到「栈空且 cur 空」。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> st = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !st.isEmpty()) {
            while (cur != null) {
                st.push(cur);
                cur = cur.left;
            }
            cur = st.pop();
            res.add(cur.val);
            cur = cur.right;
        }
        return res;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. 循环条件是 `cur != null || !st.isEmpty()`：**两个都不满足才停**，只写一个会提前退出。
2. 内层 while 只压不记值；**记值发生在 pop 之后**，这就是「左-根-右」的根。
3. 转右子树写 `cur = cur.right`，右子树为空时下一轮自然走 pop 分支。

## 边界

空树返回空列表；只有左链/只有右链的退化树也要走通。

## OD 里长什么样

OD 映射覆盖 1 道真题：**深度奇偶前序筛选**（100分，10-21 期）。（华为考频 3、小米考频 2）迭代中序 = 一路压左 + pop 记值 + 转右；Morris 是终极追问。


---

# 75 · 颜色分类

`中等` · 荷兰国旗 / 三指针 / 原地 ｜ 华为考频 **3** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 题目

只含 0/1/2 的数组，**原地**排成 0、1、2 顺序，不许用库排序。

| 输入 | 输出 |
|---|---|
| `[2,0,2,1,1,0]` | `[0,0,1,1,2,2]` |
| `[2,0,1]` | `[0,1,2]` |

约束：`1 <= n <= 300`，`nums[i] ∈ {0,1,2}`；进阶要求**一趟扫描 O(1) 空间**

## 一句话记住

> **荷兰国旗**三指针：`zero` 管 0 的右界、`two` 管 2 的左界；换到 0 时 i 敢往前走，换到 2 时 i **不能走**（换回来的还没看过）。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public void sortColors(int[] nums) {
        int zero = 0, two = nums.length - 1, i = 0;
        while (i <= two) {
            if (nums[i] == 0) {
                int t = nums[i]; nums[i] = nums[zero]; nums[zero] = t;
                zero++;
                i++;
            } else if (nums[i] == 2) {
                int u = nums[i]; nums[i] = nums[two]; nums[two] = u;
                two--;
            } else {
                i++;
            }
        }
        return;
    }
}
```

复杂度：时间 `O(n)` 一趟，空间 `O(1)`

## 三个必背点

1. 循环条件 `i <= two` 带等号：`two` 位置上的元素还没被检查过。
2. 换 0 之后 `i++`，换 2 之后 `i` 不动——**这是本题唯一的坑**。
3. 原地修改、无返回值，Java 里方法签名是 `void`。

## 边界

全 0 / 全 2 数组指针会一路对撞；`[1,2,0]` 这种「2 换回 0」的用例必须过。

## OD 里长什么样

OD 映射覆盖 1 道真题：**链表数字游戏**（100分，05-31 期）。（华为考频 3、小米考频 4）换 0 走 i、换 2 不走 i，是本题唯一易错点。


---

# 105 · 从前序与中序遍历序列构造二叉树

`中等` · 递归建树 / 哈希定位 / 分治 ｜ 华为考频 **3** ｜ OD 换皮 **1** 道

## 题目

由**前序 + 中序**遍历序列构造二叉树（值互不相同）。

| 输入 | 输出 |
|---|---|
| `pre = [3,9,20,15,7], in = [9,3,15,20,7]` | `[3,9,20,null,null,15,7]` |
| `pre = [-1], in = [-1]` | `[-1]` |

约束：`1 <= n <= 3000`，两序列长度相同、值互不相同且均为合法遍历

## 一句话记住

> 前序第一个是根；用哈希表在**中序里 O(1) 找到根的位置** `k`，左边 `k-il` 个就是左子树，据此把前序也切成两半递归。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    private int[] pre;
    private Map<Integer, Integer> idx = new HashMap<>();

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        pre = preorder;
        for (int i = 0; i < inorder.length; i++) idx.put(inorder[i], i);
        return build(0, preorder.length - 1, 0, inorder.length - 1);
    }

    private TreeNode build(int pl, int pr, int il, int ir) {
        if (pl > pr) return null;
        TreeNode root = new TreeNode(pre[pl]);
        int k = idx.get(pre[pl]);
        int leftSize = k - il;
        root.left = build(pl + 1, pl + leftSize, il, k - 1);
        root.right = build(pl + leftSize + 1, pr, k + 1, ir);
        return root;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(n)`

## 三个必背点

1. 切分公式只记一个量：`leftSize = k - il`；前序左段 = `[pl+1, pl+leftSize]`。
2. 哈希表存的是**中序值→下标**，值互不相同才敢这么存（题目保证）。
3. 递归出口 `pl > pr` 返回 null，别写成 `pl == pr`。

## 边界

斜树（全左/全右）时某一边区间为空，靠 `pl > pr` 兜住；负数值也能做 key。

## OD 里长什么样

OD 映射覆盖 1 道真题：**输出二叉树后序遍历结果**（200分，05-17 期）。（华为考频 3）哈希存中序下标，`leftSize = k - il` 一个公式切两段。


---

# 128 · 最长连续序列

`中等` · 哈希集合 / 连续序列 / O(n) ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 题目

未排序数组中**最长连续元素序列**的长度（要求 O(n)）。

| 输入 | 输出 |
|---|---|
| `[100,4,200,1,3,2]` | `4`（1,2,3,4） |
| `[0,3,7,2,5,8,4,6,0,1]` | `9` |
| `[]` | `0` |

约束：`0 <= n <= 10^5`，`-2^31 <= nums[i] <= 2^31-1`

## 一句话记住

> 全部丢进 HashSet；**只从「每段连续序列的起点」开始数**（即 `x-1` 不在集合里），向后 `x+1, x+2...` 一路数到底。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int x : nums) set.add(x);
        int best = 0;
        for (int x : set) {
            if (set.contains(x - 1)) continue;   // 只从每段的起点出发
            int len = 1;
            while (set.contains(x + len)) len++;
            best = Math.max(best, len);
        }
        return best;
    }
}
```

复杂度：时间 `O(n)` 均摊，空间 `O(n)`

## 三个必背点

1. **起点的判据是 `!set.contains(x-1)`**，漏了这行就退化成 O(n²)。
2. 遍历用 `for (int x : set)` 不是 nums：重复值只数一次。
3. 内层 while 用 `x + len` 递增探测，不用再维护游标变量。

## 边界

空数组返回 0；含重复值先靠 Set 去重；不要求原数组有序（不能排序，要求 O(n)）。

## OD 里长什么样

OD 映射覆盖 1 道真题：**智能广播合并台号**（100分，08-05 期）。（华为考频 2）只从起点数（x-1 不在集合），O(n) 的唯一钥匙。


---

# 76 · 最小覆盖子串

`困难` · 滑动窗口 / 欠账表 /  hardest 窗口题 ｜ 华为考频 **2** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

返回 `s` 中**包含 `t` 所有字符**的最小子串；不存在返回 `""`。

| 输入 | 输出 |
|---|---|
| `s = "ADOBECODEBANC", t = "ABC"` | `"BANC"` |
| `s = "a", t = "a"` | `"a"` |
| `s = "a", t = "aa"` | `""` |

约束：`1 <= |s|, |t| <= 10^5`，含大小写字母数字

## 一句话记住

> 滑动窗口 + 欠账表：`need[c] > 0` 表示还欠 c；`missing` 记总欠账，进窗口还债、出窗口加债，**欠账为 0 时收缩左边界并记答案**。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public String minWindow(String s, String t) {
        int[] need = new int[128];
        int missing = t.length();
        for (char c : t.toCharArray()) need[c]++;
        int best = Integer.MAX_VALUE, start = 0;
        for (int lo = 0, hi = 0; hi < s.length(); hi++) {
            if (need[s.charAt(hi)]-- > 0) missing--;
            while (missing == 0) {
                if (hi - lo + 1 < best) {
                    best = hi - lo + 1;
                    start = lo;
                }
                if (need[s.charAt(lo)]++ == 0) missing++;
                lo++;
            }
        }
        return best == Integer.MAX_VALUE ? "" : s.substring(start, start + best);
    }
}
```

复杂度：时间 `O(|s| + |t|)`，空间 `O(128)`

## 三个必背点

1. `need[c]-- > 0` 和 `need[c]++ == 0` 是**后置自增自减**：先判断旧值再改，一行同时完成「判断 + 更新欠账」。
2. `missing` 初值是 `t.length()`（总欠账数），不是字符种类数。
3. 无解返回空串：用 `best == MAX_VALUE` 判，别返回 null。

## 边界

t 比 s 长必无解；s、t 含大小写（128 的表够用）；答案唯一时直接 substring。

## OD 里长什么样

OD 映射覆盖 1 道真题：**小牛牛超市选品**（100分，08-23 期）。（华为考频 2、小米考频 1）欠账表 + missing：进窗还债、债清收缩、出窗加债。


---

# 124 · 二叉树中的最大路径和

`困难` · 后序 DFS / 全局最优 / 二叉树 ｜ 华为考频 **2** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 题目

返回二叉树的**最大路径和**：路径任意起终点、至少一个节点、不必过根。

| 输入 | 输出 |
|---|---|
| `[1,2,3]` | `6` |
| `[-10,9,20,null,null,15,7]` | `42`（15+20+7） |
| `[-3]` | `-3` |

约束：节点数 `∈ [0, 3*10^4]`，`-1000 <= Node.val <= 1000`

## 一句话记住

> 后序 DFS 返回「**从该节点往下走一条链**的最大和」（只能选一边）；但在每个节点处用「左链+右链+自己」更新全局答案（路径可以拐弯）。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    private int best = Integer.MIN_VALUE;

    public int maxPathSum(TreeNode root) {
        dfs(root);
        return best;
    }

    private int dfs(TreeNode node) {
        if (node == null) return 0;
        int left = Math.max(dfs(node.left), 0);
        int right = Math.max(dfs(node.right), 0);
        best = Math.max(best, node.val + left + right);
        return node.val + Math.max(left, right);
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. **返回值和更新值不一样**：返回 `val + max(left,right)`（一条链），更新用 `val + left + right`（拐弯路径）。
2. `left/right` 都要和 0 取 max：负贡献的子链直接不要。
3. 全局 `best` 初值 `MIN_VALUE`：全负树的答案也是负数。

## 边界

路径至少一个节点；全负树返回最大的单个节点值；路径不必过根。

## OD 里长什么样

OD 映射覆盖 1 道真题：**点亮战争迷雾**（200分，08-19 期）。（华为考频 2、小米考频 2）返回一条链、更新拐弯路径，两个值分离。


---

# 51 · N 皇后

`困难` · 回溯 / 约束数组 / 棋盘 ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 题目

n×n 棋盘放 n 个皇后，互不同行/列/对角线，返回**所有摆法**。

| 输入 | 输出 |
|---|---|
| `n = 4` | `[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]` |
| `n = 1` | `[["Q"]]` |

约束：`1 <= n <= 9`

## 一句话记住

> 逐行放皇后，用三个布尔数组拦冲突：列 `col[c]`、主对角线 `diag[r-c+n]`、副对角线 `anti[r+c]`；回溯时**放什么就撤什么**。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    private List<List<String>> res = new ArrayList<>();
    private int n;
    private char[][] board;
    private boolean[] col, diag, anti;

    public List<List<String>> solveNQueens(int n) {
        this.n = n;
        board = new char[n][n];
        for (char[] row : board) Arrays.fill(row, '.');
        col = new boolean[n];
        diag = new boolean[2 * n];
        anti = new boolean[2 * n];
        dfs(0);
        return res;
    }

    private void dfs(int r) {
        if (r == n) {
            List<String> one = new ArrayList<>();
            for (char[] row : board) one.add(new String(row));
            res.add(one);
            return;
        }
        for (int c = 0; c < n; c++) {
            if (col[c] || diag[r - c + n] || anti[r + c]) continue;
            board[r][c] = 'Q';
            col[c] = diag[r - c + n] = anti[r + c] = true;
            dfs(r + 1);
            board[r][c] = '.';
            col[c] = diag[r - c + n] = anti[r + c] = false;
        }
    }
}
```

复杂度：时间 `O(n!)` 级，空间 `O(n)`

## 三个必背点

1. 对角线索引：主对角线 `r - c` 会负，**加 n 偏移**；副对角线 `r + c` 天然非负，范围 `2n`。
2. 每行恰好放一个，所以递归深度 = 行号，不用 visited 行数组。
3. 收答案要**深拷贝成字符串列表**，board 是复用的。

## 边界

n=2、3 无解返回空列表；n=1 返回 `[["Q"]]`；棋盘字符是 `.` 和 `Q`。

## OD 里长什么样

OD 映射覆盖 1 道真题：**WiFi 设备网络规划**（200分，04-19 期）。（华为考频 2）列/主对角/副对角三个布尔数组拦冲突，回溯还原。


---

# 101 · 对称二叉树

`简单` · 递归 / 镜像比较 / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 题目

判断二叉树是否**镜像对称**。

| 输入 | 输出 |
|---|---|
| `[1,2,2,3,4,4,3]` | `true` |
| `[1,2,2,null,3,null,3]` | `false` |

约束：节点数 `∈ [1, 1000]`，`-100 <= Node.val <= 100`

## 一句话记住

> 把根和自己配对递归：比较 `a.left` 与 `b.right`、`a.right` 与 `b.left`——**外侧对外侧、内侧对内侧**。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public boolean isSymmetric(TreeNode root) {
        return mirror(root, root);
    }

    private boolean mirror(TreeNode a, TreeNode b) {
        if (a == null && b == null) return true;
        if (a == null || b == null) return false;
        return a.val == b.val && mirror(a.left, b.right) && mirror(a.right, b.left);
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. 空判顺序：先「都空 true」再「一空一非空 false」，反了会把 null 当值比。
2. 递归是 `mirror(a.left, b.right) && mirror(a.right, b.left)`，**交叉配**，不是 left 对 left。
3. 入口传 `(root, root)`，不用额外构造镜像树。

## 边界

单节点对称；只有一棵子树必不对称；值相同但结构歪的也要 false。

## OD 里长什么样

OD 映射覆盖 1 道真题：**寻找重复子数据**（200分，05-06 期）。（华为考频 1、小米考频 2）交叉配对 mirror(a.left, b.right)。


---

# 104 · 二叉树的最大深度

`简单` · 递归 / 深度 / 二叉树入门 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 题目

返回二叉树的**最大深度**（根到最远叶子的节点数）。

| 输入 | 输出 |
|---|---|
| `[3,9,20,null,null,15,7]` | `3` |
| `[1,null,2]` | `2` |
| `[]` | `0` |

约束：节点数 `∈ [0, 100]`

## 一句话记住

> 深度 = 1 + 左右子树深度的较大者；空树是 0。三行递归，别想复杂。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int maxDepth(TreeNode root) {
        if (root == null) return 0;
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. 出口返回 **0** 不是 1：空树没有节点，深度从叶子那层的 1 累加上来。
2. 用 `1 + max(左, 右)`，不是 `max(左,右)+1` 之外的任何变体（比如相加）。
3. 和 543 直径区分：直径是「左深+右深」的最大值，深度是取 max。

## 边界

空树 0；斜树深度 = 节点数；单节点 1。

## OD 里长什么样

OD 映射覆盖 1 道真题：**企业内部部门的最大层级**（100分，05-31 期）。（华为考频 1、小米考频 3）三行递归；和 543 是姊妹题（max vs 相加）。


---

# 79 · 单词搜索

`中等` · 回溯 / 原地标记 / 矩阵搜索 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

在字符网格里按上下左右找 `word`，**同一格不能重复用**，判断能否拼出。

| 输入 | 输出 |
|---|---|
| `board = [[A,B,C,E],[S,F,C,S],[A,D,E,E]], word = "ABCCED"` | `true` |
| `word = "SEE"` | `true` |
| `word = "ABCB"` | `false` |

约束：`1 <= m, n <= 6`，`1 <= word.length <= 15`，仅大小写字母

## 一句话记住

> 从每个格子出发 DFS 匹配 `word[k]`；**原地把走过的格子改成 `#` 当 visited**，回溯时还原。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public boolean exist(char[][] board, String word) {
        char[] w = word.toCharArray();
        for (int i = 0; i < board.length; i++) {
            for (int j = 0; j < board[0].length; j++) {
                if (dfs(board, w, i, j, 0)) return true;
            }
        }
        return false;
    }

    private boolean dfs(char[][] b, char[] w, int i, int j, int k) {
        if (k == w.length) return true;
        if (i < 0 || j < 0 || i == b.length || j == b[0].length || b[i][j] != w[k]) return false;
        char save = b[i][j];
        b[i][j] = '#';
        boolean ok = dfs(b, w, i + 1, j, k + 1) || dfs(b, w, i - 1, j, k + 1)
                  || dfs(b, w, i, j + 1, k + 1) || dfs(b, w, i, j - 1, k + 1);
        b[i][j] = save;
        return ok;
    }
}
```

复杂度：时间 `O(mn × 3^L)`，空间 `O(L)` 递归栈

## 三个必背点

1. **先判越界和字符不等再改板子**，顺序反了会污染棋盘。
2. 还原 `b[i][j] = save` 在四个方向递归**之后**、return 之前，漏了就是全局污染。
3. 四个方向用 `||` 短路：一条路走通就不试其余。

## 边界

单词比格子总数长必 false；不能重复使用同一格；单格板子要能过。

## OD 里长什么样

OD 映射覆盖 1 道真题：**单词搜索计数**（200分，08-30 期）。（华为考频 1、小米考频 1）改板子当 visited，回溯还原；先判越界再改板。


---

# 62 · 不同路径

`中等` · 网格 DP / 一维滚动 / 计数 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

m×n 网格从左上到右下，每次只能**向右或向下**，求不同路径数。

| 输入 | 输出 |
|---|---|
| `m = 3, n = 7` | `28` |
| `m = 3, n = 2` | `3` |
| `m = 1, n = 1` | `1` |

约束：`1 <= m, n <= 100`，答案 ≤ 2×10^9

## 一句话记住

> `dp[j]` = 到当前行第 j 列的路径数；**上一行的 dp[j]（从上来）+ 本行 dp[j-1]（从左来）**，一维滚动。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int uniquePaths(int m, int n) {
        int[] dp = new int[n];
        Arrays.fill(dp, 1);
        for (int i = 1; i < m; i++) {
            for (int j = 1; j < n; j++) {
                dp[j] += dp[j - 1];
            }
        }
        return dp[n - 1];
    }
}
```

复杂度：时间 `O(mn)`，空间 `O(n)`

## 三个必背点

1. 初值全 1：第 0 行每格都只有「一直向右」一条路。
2. 内层从 `j=1` 开始：`dp[0]` 每行恒为 1（一直向下）。
3. 转移就一行 `dp[j] += dp[j-1]`：等号右边旧 `dp[j]` 是上一行的值。

## 边界

m 或 n 为 1 时答案 1；只能向右/向下，不能回头。

## OD 里长什么样

OD 映射覆盖 1 道真题：**勇攀数字高峰**（200分，04-01 期）。（华为考频 1、小米考频 1）一维滚动 `dp[j] += dp[j-1]`，初值全 1。


---

# 236 · 二叉树的最近公共祖先

`中等` · 后序递归 / LCA / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 题目

返回二叉树中 p、q 的**最近公共祖先**（节点可以是自己的祖先）。

| 输入 | 输出 |
|---|---|
| `root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1` | `3` |
| `p = 5, q = 4` | `5`（祖先是自己） |

约束：节点数 `∈ [2, 10^5]`，值互不相同，p、q 一定在树中

## 一句话记住

> 后序递归：左右两边**各找到一个**目标，LCA 就是当前根；只有一边找到，就把那边的结果往上抛。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        if (root == null || root == p || root == q) return root;
        TreeNode left = lowestCommonAncestor(root.left, p, q);
        TreeNode right = lowestCommonAncestor(root.right, p, q);
        if (left != null && right != null) return root;
        return left != null ? left : right;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. 递归出口三合一：`null / p / q` 都直接返回，**p 本身可以是 LCA**。
2. 「左右都非空 → 返回 root」是本题唯一的核心判断。
3. 测试里用 `tree(5)` 造同值节点：本题按**值唯一**定位，LeetCode 原意是按引用，但值唯一时等价。

## 边界

p、q 一定存在于树中；一个是另一个的祖先时返回祖先本身。

## OD 里长什么样

OD 映射覆盖 1 道真题：**二叉树两节点间的最小跳数**（200分，07-05 期）。（华为考频 1、小米考频 3）左右各找到一个 → 当前根；只一边有 → 往上抛。


---

# 148 · 排序链表

`中等` · 归并排序 / 快慢指针 / 链表 ｜ 华为考频 **1** ｜ OD 换皮 **1** 道

## 题目

把链表排成**升序**（要求 O(n log n)）。

| 输入 | 输出 |
|---|---|
| `[4,2,1,3]` | `[1,2,3,4]` |
| `[-1,5,3,4,0]` | `[-1,0,3,4,5]` |
| `[]` | `[]` |

约束：节点数 `∈ [0, 5*10^4]`，`-10^5 <= Node.val <= 10^5`

## 一句话记住

> **归并排序**：快慢指针找中点（`prev` 记住慢指针前一位用来断链），切成两半递归排，再合并两个有序链表。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode slow = head, fast = head, prev = null;
        while (fast != null && fast.next != null) {
            prev = slow;
            slow = slow.next;
            fast = fast.next.next;
        }
        prev.next = null;
        ListNode a = sortList(head), b = sortList(slow);
        return merge(a, b);
    }

    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), cur = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) { cur.next = a; a = a.next; }
            else { cur.next = b; b = b.next; }
            cur = cur.next;
        }
        cur.next = a != null ? a : b;
        return dummy.next;
    }
}
```

复杂度：时间 `O(n log n)`，空间 `O(log n)` 递归栈

## 三个必背点

1. 断链靠 `prev.next = null`：**没有 prev 就切不开**，会无限递归栈溢出。
2. 快慢指针写法：`fast` 走两步、`slow` 走一步，`fast` 判空条件带 `fast.next`。
3. 合并时 `a.val <= b.val` 取等号放 a，保证**稳定**且不会死循环。

## 边界

空链表、单节点直接返回；全同值链表要能排；负数正常参与比较。

## OD 里长什么样

OD 映射覆盖 1 道真题：**货运装载顺序校验**（200分，10-21 期）。（华为考频 1）快慢找中点 + prev 断链 + 合并有序链表（21）。


---

# 189 · 轮转数组

`中等` · 三次翻转 / 原地 / 数组 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

把数组**向右轮转 k 位**（原地、O(1) 空间）。

| 输入 | 输出 |
|---|---|
| `nums = [1,2,3,4,5,6,7], k = 3` | `[5,6,7,1,2,3,4]` |
| `nums = [-1,-100,3,99], k = 2` | `[3,99,-1,-100]` |

约束：`1 <= n <= 10^5`，`0 <= k <= 10^5`

## 一句话记住

> **三次翻转**：整体翻 → 前 k 个翻 → 剩下翻。右旋 k 位 = 把末尾 k 个搬到前面。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public void rotate(int[] nums, int k) {
        k %= nums.length;
        if (k == 0) return;
        reverse(nums, 0, nums.length - 1);
        reverse(nums, 0, k - 1);
        reverse(nums, k, nums.length - 1);
        return;
    }

    private void reverse(int[] a, int lo, int hi) {
        while (lo < hi) {
            int t = a[lo]; a[lo] = a[hi]; a[hi] = t;
            lo++;
            hi--;
        }
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. **先 `k %= n`**：k 可以比 n 大，不取模翻转区间会越界。
2. 翻转顺序固定：全 → 前 k → 后 n-k；记成「先整体搬家再各自理顺」。
3. 原地 void 方法，测试要用 pre 块。

## 边界

k = 0 或 k = n 时数组不变；k > n 靠取模；单元素数组随便转。

## OD 里长什么样

OD 映射覆盖 1 道真题：**乘车顺序**（100分，10-25 期）。（小米考频 1）三次翻转：全 → 前 k → 后；先 k %= n。


---

# 142 · 环形链表 II

`中等` · Floyd 判环 / 快慢指针 / 链表 ｜ 华为考频 — ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 题目

返回链表**入环的第一个节点**；无环返回 null（O(1) 空间）。

| 输入 | 输出 |
|---|---|
| `[3,2,0,-4] 尾接 index 1` | 返回 index 1 的节点 |
| `[1,2] 尾接头` | 返回头节点 |
| `[1] 无环` | `null` |

约束：节点数 `∈ [0, 10^4]`，`pos` 为 -1 表示无环

## 一句话记住

> 快慢指针相遇后，**一个从头、一个从相遇点同速走**，再次相遇处就是环入口（Floyd 判环）。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
public class Solution {
    public ListNode detectCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {
                ListNode p = head;
                while (p != slow) {
                    p = p.next;
                    slow = slow.next;
                }
                return p;
            }
        }
        return null;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. 相遇后第二阶段是 `p` 从 **head** 出发、`slow` 从相遇点出发，**都走一步**。
2. 返回的是**节点引用**不是下标；无环返回 null。
3. while 条件 `fast != null && fast.next != null` 保证 `fast.next.next` 不 NPE。

## 边界

无环返回 null；环入口可以是头节点；自环（next 指自己）也要检出。

## OD 里长什么样

OD 映射覆盖 1 道真题：**灯带颜色变换**（100分，08-09 期）。（小米考频 3）Floyd 二段：相遇后 head 与相遇点同速再遇即入口。


---

# 41 · 缺失的第一个正数

`困难` · 原地哈希 / 下标映射 / 技巧 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 题目

未排序数组中**缺失的最小正整数**（要求 O(n) 时间 O(1) 空间）。

| 输入 | 输出 |
|---|---|
| `[1,2,0]` | `3` |
| `[3,4,-1,1]` | `2` |
| `[7,8,9,11,12]` | `1` |

约束：`1 <= n <= 10^5`，`-2^31 <= nums[i] <= 2^31-1`

## 一句话记住

> **原地哈希**：把值 v 换到下标 v-1 上（`while` 换到就位为止）；扫一遍，第一个 `nums[i] != i+1` 的位置就是答案。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    public int firstMissingPositive(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                int t = nums[nums[i] - 1];
                nums[nums[i] - 1] = nums[i];
                nums[i] = t;
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
}
```

复杂度：时间 `O(n)`，空间 `O(1)`

## 三个必背点

1. while 条件第三个 `nums[nums[i]-1] != nums[i]` 是**防死循环关键**：重复值不换（换了也白换）。
2. 交换要用临时变量先存 `nums[nums[i]-1]`，直接写会覆盖掉索引源。
3. 答案只可能是 `1..n+1`，所以只关心值在 `[1,n]` 内的元素。

## 边界

全正连续 1..n 返回 n+1；含重复值不能死循环；负数和大于 n 的值原地忽略。

## OD 里长什么样

OD 映射覆盖 1 道真题：**谁没交卷**（100分，07-15 期）。值 v 换到下标 v-1；重复值不换防死循环。


---

# 543 · 二叉树的直径

`简单` · 后序递归 / 边数 / 二叉树 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 题目

返回二叉树的**直径**：任意两节点间最长路径的**边数**（可以不过根）。

| 输入 | 输出 |
|---|---|
| `[1,2,3,4,5]` | `3` |
| `[1,2]` | `1` |
| `[1]` | `0` |

约束：节点数 `∈ [1, 10^4]`

## 一句话记住

> 和 104 同款递归，但**顺手记 `left + right`**：经过当前节点的最长路径 = 左深 + 右深（边数）。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class Solution {
    private int best = 0;

    public int diameterOfBinaryTree(TreeNode root) {
        depth(root);
        return best;
    }

    private int depth(TreeNode node) {
        if (node == null) return 0;
        int left = depth(node.left);
        int right = depth(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    }
}
```

复杂度：时间 `O(n)`，空间 `O(h)`

## 三个必背点

1. 直径记的是**边数**：`left + right`，不加 1；深度返回才加 1。
2. `best` 在递归**内部**更新，入口方法返回 best 而不是 depth(root)。
3. 和 124 区分：124 是节点值和且可负要夹 0，543 是边数天然非负。

## 边界

单节点直径 0；斜树直径 = 边数 = n-1；最长路径可以不过根。

## OD 里长什么样

OD 映射覆盖 1 道真题：**部门绩效汇总**（200分，08-26 期）。（小米考频 1）记 `left + right`（边数）；深度返回才 +1。


---

# 295 · 数据流的中位数

`困难` · 对顶堆 / 设计 / 中位数 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 题目

设计数据结构：`addNum` 加数、`findMedian` 返回当前所有数的**中位数**。

| 输入 | 输出 |
|---|---|
| `addNum(1); addNum(2); findMedian()` | `1.5` |
| `addNum(3); findMedian()` | `2.0` |

约束：`-10^5 <= num <= 10^5`，findMedian 前至少一个元素，调用 ≤ 5×10^4

## 一句话记住

> **对顶堆**：`small` 大顶堆存较小一半、`large` 小顶堆存较大一半；保持 `small` 比 `large` 多 0 或 1 个，中位数就在堆顶。

## Java（最优时间复杂度）

> 速记版已是该题的最优时间复杂度解法，此处沿用同一份代码。

```java
class MedianFinder {
    private final Queue<Integer> small = new PriorityQueue<>(Collections.reverseOrder());
    private final Queue<Integer> large = new PriorityQueue<>();

    public MedianFinder() {
    }

    public void addNum(int num) {
        small.offer(num);
        large.offer(small.poll());
        if (large.size() > small.size()) {
            small.offer(large.poll());
        }
    }

    public double findMedian() {
        if (small.size() > large.size()) return small.peek();
        return (small.peek() + large.peek()) / 2.0;
    }
}
```

复杂度：addNum `O(log n)`，findMedian `O(1)`

## 三个必背点

1. 平衡口诀：**先塞 small、弹给 large、large 多了再还回 small**，三步保证 small ≥ large 且差 ≤1。
2. `small` 要**大顶堆**：`new PriorityQueue<>(Collections.reverseOrder())`。
3. 偶数个时 `(a + b) / 2.0` 带 `.0`，整数除法会丢精度。

## 边界

调用 findMedian 前至少有一个元素；负数、重复值都正常；返回 double。

## OD 里长什么样

OD 映射覆盖 1 道真题：**仓库查询**（100分，08-26 期）。对顶堆保持 small 多一个；中位数在堆顶。
