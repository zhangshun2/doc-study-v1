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

# OD B 组 27 题 · 注解版（思路讲解 + 逐行标注）

> 每道题三页：**正式内容**（题干 + 答案卡）→ **思路讲解**（为什么这么想）→ **代码注解**（完整代码 + 逐行标注）。三页各有主标题，侧边目录里两页注解挂在题目条目下的子标题。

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

# 20 · 有效的括号 · 思路讲解

`简单` · 栈 / 括号匹配 / 字符串 ｜ 华为考频 **16** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 一句话思路

> 栈里只存**左括号**；遇到右括号就弹出栈顶配对，配不上或栈空直接 false；最后栈必须空。

## 分步推导

1. 括号匹配的本质是「**后出现的左括号先被闭合**」，这正是栈的 LIFO 顺序，所以想到栈。
2. 左括号没有判断余地，直接压栈；右括号才需要动作：它必须和**栈顶**那个左括号同类型。
3. 栈空却来了右括号 = 没有左括号可配，立刻 false；栈顶不匹配 = 类型错，也立刻 false。
4. 扫完后栈里若还剩左括号，说明有括号没被闭合，返回 `st.isEmpty()` 一并处理。

复杂度：时间 `O(n)`，空间 `O(n)`。

## 为什么是它

每个字符只看一次、栈操作 O(1)，所以 O(n)；栈深最坏 n。这已经是下限，没有更优版本。


---

# 20 · 有效的括号 · 代码注解

`简单` · 栈 / 括号匹配 / 字符串 ｜ 华为考频 **16** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `Deque<Character> st = new ArrayDeque<>();`：栈里**只放左括号**，右括号永远不进栈，所以栈大小 ≤ n/2。
- **L8** `char open = c == ')' ? '(' : c == ']' ? '[' : '{';`：把右括号**翻译**成它该配的左括号，后面只需比较字符相等，不用三组 if。
- **L9** `if (st.isEmpty() || st.pop() != open) return false;`：短路顺序很重要：先判空再 pop，否则空栈 pop 抛异常；`||` 保证失败即返回。
- **L12** `return st.isEmpty();`：收尾判空处理 `"(("` 这类「左括号过剩」，和开头的「右括号过剩」对称。

## 易错

把右括号也压栈、或者用 Map 存配对关系，都能过但代码变长；三元链是本题最短写法。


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

# 15 · 三数之和 · 思路讲解

`中等` · 排序 / 双指针 / 去重 ｜ 华为考频 **13** ｜ 小米考频 **10** ｜ OD 换皮 **1** 道

## 一句话思路

> 排序后固定 `i`，剩下两数用**双指针**夹逼；三层去重：`i` 跳过同值、找到答案后 `lo/hi` 跳过同值。

## 分步推导

1. 暴力三重循环 O(n³) 且去重极难，先**排序**把无序问题变有序问题。
2. 排序后固定最小数 `nums[i]`，问题退化成「在 i 右侧找两数和为 `-nums[i]`」——这就是有序数组两数之和，双指针 O(n)。
3. 重复三元组来自重复的起点和重复的配对值，所以去重做在两处：`i` 与 `nums[i-1]` 相同就跳过；命中后 `lo/hi` 跳过相邻同值。
4. `nums[i] > 0` 时三数都 ≥ nums[i] > 0，和不可能为 0，直接 break 剪掉大半循环。

复杂度：时间 `O(n²)`，空间 `O(log n)`（排序栈）。

## 为什么是它

排序 O(n log n) + 外层 n × 内层双指针 O(n) = O(n²)，是三数之和的已知最优；哈希做法去重代价更高。


---

# 15 · 三数之和 · 代码注解

`中等` · 排序 / 双指针 / 去重 ｜ 华为考频 **13** ｜ 小米考频 **10** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L6** `if (nums[i] > 0) break;`：排序后的剪枝：最小数为正，三数和必为正。
- **L7** `if (i > 0 && nums[i] == nums[i - 1]) continue;`：起点去重：同一个值做最小数只会产生重复答案。注意是和**前一个**比。
- **L13** `while (lo < hi && nums[lo] == nums[lo + 1]) lo++;`：命中后先跳过 lo 侧的重复值，再统一 lo++/hi--，两步合起来才不重不漏。
- **L17** `} else if (sum < 0) {`：和太小说明左指针的数太小，lo++；反之 hi--。有序性保证方向唯一。

## 易错

去重写成 `nums[i] == nums[i+1]` 会漏掉 `[-1,-1,2]` 这种合法答案（两个 -1 分别当第一、二个数）。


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

# 5 · 最长回文子串 · 思路讲解

`中等` · 中心扩展 / 回文 / Manacher ｜ 华为考频 **9** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 一句话思路

> **Manacher**：插 `#` 把奇偶统一，`p[i]` = 以 i 为中心的回文半径；利用已算过的镜像 `p[2c-i]` 跳过重复比较，均摊 `O(n)`。

## 分步推导

1. 枚举中心比枚举两端自然：回文关于中心对称，中心定了向两边扩即可验证。
2. 但中心扩展是 O(n²)；要 O(n) 就上 **Manacher**：先在字符间插 `#`（首尾再加 `^` `$` 哨兵），把奇偶长度统一成奇数。
3. 定义 `p[i]` = 新串里以 i 为中心的回文半径。关键性质：`p` 数组对应的原串回文长度恰好等于 `p[i]`。
4. 维护「当前能到最右的回文」的 center 和 right：i 在 right 内时，镜像位置 `2*center-i` 的半径可以直接抄，但要用 `right-i` 截断（镜像回文可能伸出已知边界）。
5. 抄完半径后再朴素向外扩（均摊 O(1)），并用 i 的回文右界尝试推进 right。
6. 最后取最大半径的位置 ci，还原原串起点 `(ci - best) / 2`、长度 `best`。

复杂度：时间 `O(n)`，空间 `O(n)`。

## 为什么是它

Manacher 均摊 O(n)：每个字符最多被「朴素扩」成功一次，right 单调不减。这是回文子串问题的理论最优。


---

# 5 · 最长回文子串 · 代码注解

`中等` · 中心扩展 / 回文 / Manacher ｜ 华为考频 **9** ｜ 小米考频 **5** ｜ OD 换皮 **1** 道

## 代码（注解基于最优版）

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

## 逐行标注

- **L6** `for (char c : s.toCharArray()) t.append('#').append(c);`：插 `#` 把偶数长回文也变成奇数长（`bb` → `#b#b#`），一种中心逻辑全覆盖。
- **L10** `p[i] = i < right ? Math.min(right - i, p[2 * center - i]) : 0;`：镜像初始化：`2*center-i` 是 i 关于 center 的对称点；`right-i` 截断保证不抄过界。
- **L11** `while (t.charAt(i + p[i] + 1) == t.charAt(i - p[i] - 1)) p[i]++;`：哨兵 `^` `$` 让扩到边界自动停，不用写越界判断。
- **L12** `if (i + p[i] > right) {`：只有 i 的回文伸出已知右界时才更新 center/right，right 单调不减是均摊 O(n) 的来源。
- **L24** `int start = (ci - best) / 2;`：新串半径 best = 原串回文长度；起点换算公式背住即可。

## 易错

笔试写中心扩展（O(n²)）完全够；Manacher 只在面试追问 O(n) 时上，别在笔试默写它。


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

# 53 · 最大子数组和 · 思路讲解

`中等` · Kadane / 动态规划 / 子数组 ｜ 华为考频 **7** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 一句话思路

> **Kadane**：`cur` = 以 i 结尾的最大子数组和；旧 `cur` 是负贡献就扔掉从 `nums[i]` 重新起头。

## 分步推导

1. 子数组 O(n²) 枚举太多；观察「以 i 结尾的子数组」只有 n 个，把问题压缩到 n 个状态。
2. 定义 `cur` = 以当前位置结尾的最大和：要么把前面那段接上（cur + x），要么前面是负贡献、从 x 重新起头。
3. 两者取 max 就是 Kadane 转移；全局答案 best 在每步之后刷新。
4. 初值必须用 nums[0]：全负数组的合法答案也是负数，用 0 初始化会得到错误的 0。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

一次扫描、两个变量，O(n)/O(1)，已是下限。


---

# 53 · 最大子数组和 · 代码注解

`中等` · Kadane / 动态规划 / 子数组 ｜ 华为考频 **7** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `int best = nums[0], cur = nums[0];`：两个初值都锚在第一个元素上，避免「空子数组」这个非法解混进来。
- **L5** `cur = Math.max(nums[i], cur + nums[i]);`：转移只有两种选择：接上 or 重起。负贡献的旧 cur 在这一步被自然丢弃。
- **L6** `best = Math.max(best, cur);`：best 记录的是**历史所有结尾位置**的最大值，不是最后一个 cur。

## 易错

和 713/1004 等滑窗题混淆：本题有负数，窗口不单调，**不能**用滑动窗口。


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

# 322 · 零钱兑换 · 思路讲解

`中等` · 完全背包 / 最少枚数 / DP ｜ 华为考频 **7** ｜ OD 换皮 **1** 道

## 一句话思路

> `dp[i]` = 凑出 i 的**最少枚数**；每个金额试所有硬币取最小；初值设 `amount+1` 当「无穷大」。

## 分步推导

1. 「最少枚数」是典型完全背包：金额是容量，硬币是物品且无限取。
2. 定义 dp[i] = 凑出 i 的最少枚数；转移：最后一枚是 c，则 dp[i] = dp[i-c] + 1，对所有 c 取 min。
3. 不可达状态需要一个「无穷大」：取 amount+1（任何真实答案枚数 ≤ amount），最后用它判 -1。
4. dp[0] = 0 是唯一种子：凑 0 元不需要硬币。

复杂度：时间 `O(amount × n)`，空间 `O(amount)`。

## 为什么是它

O(amount × n) 是伪多项式最优；硬币面额无规律时没有更快的通用解法。


---

# 322 · 零钱兑换 · 代码注解

`中等` · 完全背包 / 最少枚数 / DP ｜ 华为考频 **7** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L4** `Arrays.fill(dp, amount + 1);`：用 amount+1 当 ∞：比任何合法答案都大，且 dp[i-c]+1 不会溢出 int。
- **L5** `dp[0] = 0;`：种子状态；若漏了这行，所有 dp 都保持 ∞，全返回 -1。
- **L8** `if (c <= i && dp[i - c] + 1 < dp[i]) {`：c <= i 保证下标非负；min 转移体现「最少枚数」，和 518 的累加转移是镜像关系。
- **L13** `return dp[amount] > amount ? -1 : dp[amount];`：∞ 的判定：仍等于初始的大数说明凑不出。

## 易错

把转移写成 `dp[i] += dp[i-c]` 就变成数组合数（518）；min 与 sum 一字之差、题意全变。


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

# 45 · 跳跃游戏 II · 思路讲解

`中等` · 贪心 / 跳跃 / 边界分批 ｜ 华为考频 **5** ｜ OD 换皮 **1** 道

## 一句话思路

> 贪心按「**这一跳能到的边界**」分批：走到边界 `curEnd` 时必须起跳，跳数 +1，新边界换成期间探到的最远 `farthest`。

## 分步推导

1. 每步都「尽量跳远」并不对（可能落在 0 上），但**跳数最少**的结构是：第 t 跳能到的范围是一个连续区间。
2. 于是按区间分批：在区间 [.., curEnd] 内走时，顺手记录能探到的最远 farthest。
3. 走到 curEnd 说明这一跳的额度用完，必须起跳：jumps++，新区间右端就是 farthest。
4. 最后一格不需要再跳，所以循环到 n-2 为止。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

每个下标访问一次，O(n)/O(1)，最优。


---

# 45 · 跳跃游戏 II · 代码注解

`中等` · 贪心 / 跳跃 / 边界分批 ｜ 华为考频 **5** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L4** `for (int i = 0; i < nums.length - 1; i++) {`：停在 n-2：站在终点不算跳，多走一步会多计一次。
- **L5** `farthest = Math.max(farthest, i + nums[i]);`：在当前跳的额度内不断试探能到的最远处，作为下一跳的右界。
- **L6** `if (i == curEnd) {`：额度用完的时刻就是起跳时刻；贪心的正确性来自「区间内任意点起跳都不优于在边界起跳」。
- **L8** `curEnd = farthest;`：新旧边界交接：下一跳的活动范围更新为刚才探到的最远。

## 易错

和 55 跳跃游戏（只判可达）混淆：55 只需维护 farthest ≥ n-1，不用计数。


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

# 300 · 最长递增子序列 · 思路讲解

`中等` · LIS / 二分 / 耐心排序 ｜ 华为考频 **5** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> **耐心排序**：`tails[k]` = 长度为 k+1 的递增子序列的**最小结尾**；它单调递增，所以新元素用二分找第一个 ≥ 它的位置替换，找不到就追加。

## 分步推导

1. O(n²) DP：dp[i] = 以 i 结尾的 LIS 长度，往前找所有能接的 j 取 max。好背但慢。
2. 优化视角：我们只关心「长度为 L 的递增子序列，结尾最小能是多少」，记作 tails[L-1]。
3. tails 单调递增（长的结尾不可能比短的小），所以新元素 x 可以**二分**找第一个 ≥ x 的位置替换。
4. x 比所有结尾都大 → 能延长序列，append；否则替换掉第一个 ≥ x 的结尾，保持 tails 尽量小。
5. 最终 tails 的长度就是答案（tails 内容本身不是真实子序列）。

复杂度：时间 `O(n log n)`，空间 `O(n)`。

## 为什么是它

tails 二分把内层 O(n) 降到 O(log n)，总 O(n log n)，是 LIS 的已知最优。


---

# 300 · 最长递增子序列 · 代码注解

`中等` · LIS / 二分 / 耐心排序 ｜ 华为考频 **5** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于最优版）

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

## 逐行标注

- **L8** `if (tails.get(mid) < x) lo = mid + 1;`：找「第一个 ≥ x 的位置」：tails[mid] < x 说明 x 还能接在更长的序列后面，往右找。
- **L11** `if (lo == tails.size()) tails.add(x);`：比所有结尾都大 → 序列变长，这是唯一让答案 +1 的分支。
- **L12** `else tails.set(lo, x);`：替换不改变当前长度，但让该长度的结尾更小，为后续扩展留余地。
- **L14** `return tails.size();`：长度即答案；切勿返回 tails 本身当子序列。

## 易错

非严格递增（可相等）时把 `<` 全改成 `<=`；本题是严格递增，保持 `<`。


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

# 54 · 螺旋矩阵 · 思路讲解

`中等` · 模拟 / 边界收缩 / 矩阵 ｜ 华为考频 **4** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 一句话思路

> 四个边界 `top/bottom/left/right` 围成一圈，按「右→下→左→上」剥洋葱；**走完一条边立刻收缩对应边界**，后两条边要先检查边界还活着。

## 分步推导

1. 螺旋没有数学公式，只能**模拟**；模拟的难点是「什么时候拐弯、什么时候停」。
2. 用四个边界把未遍历区域框成一个矩形，每走完一条边，对应边界向内收缩一格。
3. 顺序固定：上边（左→右）、右边（上→下）、下边（右→左）、左边（下→上）。
4. 单行/单列矩阵在走完前两条边后矩形已退化，后两条边必须先检查边界是否还有效，否则会重复添加。

复杂度：时间 `O(mn)`，空间 `O(1)`（不计结果）。

## 为什么是它

每个元素恰好访问一次，O(mn) 最优。


---

# 54 · 螺旋矩阵 · 代码注解

`中等` · 模拟 / 边界收缩 / 矩阵 ｜ 华为考频 **4** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L5** `while (top <= bottom && left <= right) {`：矩形还活着就继续剥；两个条件缺一不可。
- **L7** `top++;`：走完上边立刻收缩，下一条边的起点才是对的。
- **L10** `if (top <= bottom) {`：第三边的守卫：单行矩阵此时 top 已越过 bottom，再走会把上边重复加。
- **L14** `if (left <= right) {`：第四边的守卫：单列矩阵同理。

## 易错

收缩和遍历的先后顺序写反（先收缩再走）会漏掉整行整列。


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

# 70 · 爬楼梯 · 思路讲解

`简单` · 斐波那契 / 滚动变量 / DP 入门 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 斐波那契：到第 i 阶 = 到 i-1 阶（迈 1 步）+ 到 i-2 阶（迈 2 步）；两个滚动变量推到 n。

## 分步推导

1. 到第 i 阶的最后一步只有两种：从 i-1 迈 1 步，或从 i-2 迈 2 步。
2. 两类方案互不重叠且覆盖全部，所以 f(i) = f(i-1) + f(i-2)，斐波那契。
3. 只需要前两项，用两个滚动变量 a、b 往前推，省掉数组。
4. n ≤ 45 且 f(45) ≈ 1.84e9 < 2^31，int 安全、无需取模。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

O(n)/O(1)；矩阵快速幂可 O(log n) 但 n ≤ 45 毫无必要。


---

# 70 · 爬楼梯 · 代码注解

`简单` · 斐波那契 / 滚动变量 / DP 入门 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `int a = 1, b = 1;`：f(0)=1、f(1)=1：空台阶算 1 种方案，和青蛙跳台阶一致。
- **L5** `int c = a + b;`：递推本体；不取模是本题与剑指 10-II 的唯一区别。
- **L9** `return b;`：循环结束时 b 恰好是 f(n)；n<2 时循环不执行，直接返回 b=f(n)。

## 易错

和「剑指 Offer 10-II」背串：那题每步 `% 1000000007`，这题不取模。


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

# 94 · 二叉树的中序遍历 · 思路讲解

`简单` · 二叉树 / 中序 / 迭代栈 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 迭代中序：**一路向左压栈**，压不动了就弹一个、记值、转去它的右子树，循环到「栈空且 cur 空」。

## 分步推导

1. 递归中序一行写完，但面试常要迭代版：用栈显式模拟「一路向左」的调用栈。
2. 外层循环维持「还有活没干完」= cur 非空或栈非空。
3. 内层循环把左链全部压栈（对应递归 descent）；压不动时弹栈顶 = 回到父节点，记值。
4. 记完值转向右子树：右子树为空则下一轮继续弹栈，正好是「左-根-右」。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

每个节点入栈出栈各一次，O(n)/O(h)，与递归同阶且无栈溢出风险。


---

# 94 · 二叉树的中序遍历 · 代码注解

`简单` · 二叉树 / 中序 / 迭代栈 ｜ 华为考频 **3** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L6** `while (cur != null || !st.isEmpty()) {`：双条件：cur 空但栈里还有未记值的节点时不能停。
- **L8** `st.push(cur);`： descent：先压再往左，栈顶永远是「还没记值的最左未访问节点」。
- **L11** `cur = st.pop();`：弹栈 = 左子树处理完毕，轮到根。
- **L12** `res.add(cur.val);`：记值位置在 pop 之后、转右之前，正是中序的「根」。
- **L13** `cur = cur.right;`：转向右子树；为 null 时下一轮直接走 pop 分支回溯。

## 易错

把记值放在 push 旁边就变成前序；放在转右之后就变成后序风格，位置是三种遍历的唯一区别。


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

# 75 · 颜色分类 · 思路讲解

`中等` · 荷兰国旗 / 三指针 / 原地 ｜ 华为考频 **3** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 一句话思路

> **荷兰国旗**三指针：`zero` 管 0 的右界、`two` 管 2 的左界；换到 0 时 i 敢往前走，换到 2 时 i **不能走**（换回来的还没看过）。

## 分步推导

1. 只有三种值，排序信息量极低，不需要比较排序；目标是**一趟扫描、原地**。
2. 维护三个区域：[0,zero) 全是 0、(two,n) 全是 2、中间是待检查区。
3. i 扫到 0：和 zero 交换，zero 右移；换过来的是已检查区的值（只可能是 0 或 1），i 可以放心前进。
4. i 扫到 2：和 two 交换，two 左移；但换回来的值**没检查过**，i 原地不动再看一次。
5. i 扫到 1：本来就属于中间区，直接前进。

复杂度：时间 `O(n)` 一趟，空间 `O(1)`。

## 为什么是它

一趟扫描 O(n)、O(1) 空间，满足进阶要求，即最优。


---

# 75 · 颜色分类 · 代码注解

`中等` · 荷兰国旗 / 三指针 / 原地 ｜ 华为考频 **3** ｜ 小米考频 **4** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L4** `while (i <= two) {`：带等号：two 位置上的元素尚未检查，循环必须覆盖到它。
- **L7** `zero++;`：换 0 后 zero 区扩大；此时 i 位置已是合法值，i++ 安全。
- **L11** `two--;`：换 2 后 two 区扩大；i 不动，因为从 two 换回来的值未知。
- **L12** `} else {`：值为 1 的分支：什么都不做，i++。

## 易错

换 2 之后写 i++ 是本题最经典错误：`[1,2,0]` 这类用例会把 0 漏在中间。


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

# 105 · 从前序与中序遍历序列构造二叉树 · 思路讲解

`中等` · 递归建树 / 哈希定位 / 分治 ｜ 华为考频 **3** ｜ OD 换皮 **1** 道

## 一句话思路

> 前序第一个是根；用哈希表在**中序里 O(1) 找到根的位置** `k`，左边 `k-il` 个就是左子树，据此把前序也切成两半递归。

## 分步推导

1. 前序的第一个元素必是根；中序里根把序列切成「左子树 | 根 | 右子树」。
2. 在中序里找根的位置如果线性扫是 O(n²)，预建哈希表「值→中序下标」降到 O(1)。
3. 左子树节点数 leftSize = k - il，据此把前序也切成 [pl+1, pl+leftSize] 和剩余两段。
4. 递归建左右子树；区间空（pl > pr）返回 null。

复杂度：时间 `O(n)`，空间 `O(n)`。

## 为什么是它

每个节点处理一次，O(n)；哈希 O(n) 空间换定位速度，已最优。


---

# 105 · 从前序与中序遍历序列构造二叉树 · 代码注解

`中等` · 递归建树 / 哈希定位 / 分治 ｜ 华为考频 **3** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L7** `for (int i = 0; i < inorder.length; i++) idx.put(inorder[i], i);`：值互不相同才敢用值做 key；一次建表、全程 O(1) 查询。
- **L14** `int k = idx.get(pre[pl]);`：当前子树的根在中序里的位置，是切分的唯一依据。
- **L15** `int leftSize = k - il;`：中序里根左边的个数 = 左子树节点数；前序左段长度与它相同。
- **L16** `root.left = build(pl + 1, pl + leftSize, il, k - 1);`：前序左段紧跟根之后；中序左段在根左边。两个区间长度必然相等。

## 易错

前序右段起点是 pl+leftSize+1，漏了 +1 会把根重复用一次。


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

# 128 · 最长连续序列 · 思路讲解

`中等` · 哈希集合 / 连续序列 / O(n) ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 全部丢进 HashSet；**只从「每段连续序列的起点」开始数**（即 `x-1` 不在集合里），向后 `x+1, x+2...` 一路数到底。

## 分步推导

1. 要求 O(n) 就排除了排序（O(n log n)），只能用哈希。
2. 全部入 Set 后，一条连续序列会被它的每个元素各数一遍 → O(n²)；必须让**只有起点**才数。
3. 起点特征：x-1 不在集合里。从起点出发 while 探测 x+1, x+2… 数出整段长度。
4. 每个元素最多被「起点扫描」经过一次，均摊 O(n)。

复杂度：时间 `O(n)` 均摊，空间 `O(n)`。

## 为什么是它

均摊 O(n) 时间、O(n) 空间，是本题要求的最优解。


---

# 128 · 最长连续序列 · 代码注解

`中等` · 哈希集合 / 连续序列 / O(n) ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L7** `if (set.contains(x - 1)) continue;`：只从段首出发：这一行把复杂度从 O(n²) 降到 O(n)，是本题灵魂。
- **L9** `while (set.contains(x + len)) len++;`：从起点连续往后数；len 从 1 起（x 自己）。
- **L6** `for (int x : set) {`：遍历 Set 而非 nums：重复值只触发一次判断。

## 易错

用 nums 遍历 + contains(x-1) 判断也能过，但重复值会重复探测；遍历 set 更干净。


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

# 76 · 最小覆盖子串 · 思路讲解

`困难` · 滑动窗口 / 欠账表 /  hardest 窗口题 ｜ 华为考频 **2** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> 滑动窗口 + 欠账表：`need[c] > 0` 表示还欠 c；`missing` 记总欠账，进窗口还债、出窗口加债，**欠账为 0 时收缩左边界并记答案**。

## 分步推导

1. 「包含 t 全部字符的最小子串」= 可变长滑动窗口的标准形态：右扩到满足、左缩到刚好不满足。
2. 用 need[128] 当欠账表：need[c] > 0 表示还欠 c 几个；missing 记总欠账数。
3. 右指针进窗：该字符欠账减 1；若减之前 > 0 说明还的是真债，missing--。
4. missing == 0 时窗口已合法：记答案，然后左指针出窗（欠账加回），直到重新欠债。
5. 自增自减的后置写法让「判断旧值 + 更新」合成一行。

复杂度：时间 `O(|s| + |t|)`，空间 `O(128)`。

## 为什么是它

左右指针各走一遍 s，O(|s|+|t|)，最优。


---

# 76 · 最小覆盖子串 · 代码注解

`困难` · 滑动窗口 / 欠账表 /  hardest 窗口题 ｜ 华为考频 **2** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L8** `if (need[s.charAt(hi)]-- > 0) missing--;`：进窗还债：后置 -- 先取旧值判断是否真欠债，再更新表。
- **L9** `while (missing == 0) {`：债清即合法：进入收缩循环。
- **L10** `if (hi - lo + 1 < best) {`：只在合法窗口内记答案；best 记长度、start 记起点，最后 substring。
- **L14** `if (need[s.charAt(lo)]++ == 0) missing++;`：出窗加债：旧值 0 表示这个字符刚好不欠，拿走就重新欠 1。

## 易错

missing 初值写成字符种类数：t 有重复字符时会提前认为已覆盖。初值必须是 t.length()。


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

# 124 · 二叉树中的最大路径和 · 思路讲解

`困难` · 后序 DFS / 全局最优 / 二叉树 ｜ 华为考频 **2** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 后序 DFS 返回「**从该节点往下走一条链**的最大和」（只能选一边）；但在每个节点处用「左链+右链+自己」更新全局答案（路径可以拐弯）。

## 分步推导

1. 路径「可以拐弯一次」：在某个节点处把左链和右链拼起来。拐弯点在哪不知道 → 每个节点都试。
2. DFS 返回「从该节点往下、只走一条链」的最大和：`val + max(left, right)`，负贡献的子链用 0 截断。
3. 但在返回之前，用「左链 + 右链 + 自己」更新全局 best——这才是拐弯路径的和。
4. 返回值与更新值分离，是本题唯一难点：返回的必须是一条链（父节点还要接着用），更新的可以是拐弯的（已经是完整路径）。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

每个节点访问一次，O(n)/O(h)，最优。


---

# 124 · 二叉树中的最大路径和 · 代码注解

`困难` · 后序 DFS / 全局最优 / 二叉树 ｜ 华为考频 **2** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L11** `int left = Math.max(dfs(node.left), 0);`：负贡献子链直接不要（和 0 取 max），等价于「这条链不选」。
- **L13** `best = Math.max(best, node.val + left + right);`：拐弯路径只在当前节点处成立，所以在这里更新全局答案。
- **L14** `return node.val + Math.max(left, right);`：返回给父节点的必须是一条链：左右只能选一边。

## 易错

全负树：best 初值 MIN_VALUE，且 max(…,0) 保证链可以为「只含自己」。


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

# 51 · N 皇后 · 思路讲解

`困难` · 回溯 / 约束数组 / 棋盘 ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 逐行放皇后，用三个布尔数组拦冲突：列 `col[c]`、主对角线 `diag[r-c+n]`、副对角线 `anti[r+c]`；回溯时**放什么就撤什么**。

## 分步推导

1. 每行恰好一个皇后 → 递归深度 = 行号，逐行枚举列。
2. 冲突检测如果扫棋盘是 O(n)，用三个布尔数组 O(1)：列 col[c]、主对角 r-c（加 n 偏移防负）、副对角 r+c。
3. 放皇后 = 改 board + 置三个标记；递归返回后全部还原（回溯）。
4. r == n 说明 n 行都放好了，把棋盘快照成字符串列表收进答案。

复杂度：时间 `O(n!)` 级，空间 `O(n)`。

## 为什么是它

解的数量本身就是 O(n!) 级，枚举不可避免；优化只在常数（位运算版），不必背。


---

# 51 · N 皇后 · 代码注解

`困难` · 回溯 / 约束数组 / 棋盘 ｜ 华为考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L26** `if (col[c] || diag[r - c + n] || anti[r + c]) continue;`：一行拦三种冲突；主对角线索引加 n 是因为 r-c ∈ (-n, n)。
- **L27** `board[r][c] = 'Q';`：放置；board 是全局复用的 char 矩阵，收答案时才转字符串。
- **L28** `col[c] = diag[r - c + n] = anti[r + c] = true;`：三个标记同时置位，保证下一行的检测是 O(1)。
- **L30** `board[r][c] = '.';`：回溯还原：放什么就撤什么，顺序与放置相反。

## 易错

收答案时 `new String(row)` 是深拷贝；直接存 char[] 引用会被后续回溯改坏。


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

# 101 · 对称二叉树 · 思路讲解

`简单` · 递归 / 镜像比较 / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 一句话思路

> 把根和自己配对递归：比较 `a.left` 与 `b.right`、`a.right` 与 `b.left`——**外侧对外侧、内侧对内侧**。

## 分步推导

1. 对称 = 左子树和右子树互为镜像。镜像的定义递归地是：值相等，且 a 的左 ↔ b 的右、a 的右 ↔ b 的左。
2. 入口传 (root, root)，让根和自己配对，省掉特判。
3. 空判两行：都空 true；一空一非空 false。顺序不能反。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

每个节点访问一次，O(n)/O(h)，最优。


---

# 101 · 对称二叉树 · 代码注解

`简单` · 递归 / 镜像比较 / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **2** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L7** `if (a == null && b == null) return true;`：两边同时到底，这一段对称。
- **L8** `if (a == null || b == null) return false;`：一边到底一边还有 → 结构不对称。必须在值比较之前判。
- **L9** `return a.val == b.val && mirror(a.left, b.right) && mirror(a.right, b.left);`：交叉配对是镜像的本质：外侧对外侧、内侧对内侧。

## 易错

写成 mirror(a.left, b.left) 就变成「判断两棵树相同」（100 题），不是对称。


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

# 104 · 二叉树的最大深度 · 思路讲解

`简单` · 递归 / 深度 / 二叉树入门 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 一句话思路

> 深度 = 1 + 左右子树深度的较大者；空树是 0。三行递归，别想复杂。

## 分步推导

1. 深度定义递归：空树 0；否则 1 + 左右子树深度的较大者。
2. 没有别的状态要维护，三行写完。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

O(n)/O(h)，最优。


---

# 104 · 二叉树的最大深度 · 代码注解

`简单` · 递归 / 深度 / 二叉树入门 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

```java
class Solution {
    public int maxDepth(TreeNode root) {
        if (root == null) return 0;
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }
}
```

## 逐行标注

- **L3** `if (root == null) return 0;`：出口返回 0：深度从叶子那层的 1 一路累加上来。
- **L4** `return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));`：取 max 不是相加：深度是最长那条链。

## 易错

和 543 混淆：543 记 left+right（直径，边数），104 取 max+1（深度，节点数）。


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

# 79 · 单词搜索 · 思路讲解

`中等` · 回溯 / 原地标记 / 矩阵搜索 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> 从每个格子出发 DFS 匹配 `word[k]`；**原地把走过的格子改成 `#` 当 visited**，回溯时还原。

## 分步推导

1. 单词要连续拼出 → 从每个格子出发做 DFS，匹配 word[k]。
2. visited 不用额外数组：把走过的格子临时改成 '#'（不可能等于任何字母），回溯时还原。
3. 递归先判终止（k == len）和非法（越界/字符不等），再改板子、四向扩展、还原。
4. 四个方向用 || 短路，一条路通就返回 true。

复杂度：时间 `O(mn × 3^L)`，空间 `O(L)` 递归栈。

## 为什么是它

最坏 O(mn·3^L)（每步最多 3 个新方向），回溯题的标准复杂度，无更优通用解。


---

# 79 · 单词搜索 · 代码注解

`中等` · 回溯 / 原地标记 / 矩阵搜索 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L13** `if (k == w.length) return true;`：终止条件放在最前：k 走完说明整词匹配成功。
- **L14** `if (i < 0 || j < 0 || i == b.length || j == b[0].length || b[i][j] != w[k]) return false;`：越界与字符不等合并成一行剪枝；必须在改板子之前判。
- **L16** `b[i][j] = '#';`：原地标记 visited，省一个 boolean 数组。
- **L19** `b[i][j] = save;`：回溯还原：无论成功失败都要还原本字符，否则污染其它起点的搜索。

## 易错

还原写在 `return ok` 之后就不会执行；必须在 return 之前。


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

# 62 · 不同路径 · 思路讲解

`中等` · 网格 DP / 一维滚动 / 计数 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> `dp[j]` = 到当前行第 j 列的路径数；**上一行的 dp[j]（从上来）+ 本行 dp[j-1]（从左来）**，一维滚动。

## 分步推导

1. 到 (i,j) 只能从 (i-1,j) 或 (i,j-1) 来 → dp[i][j] = dp[i-1][j] + dp[i][j-1]。
2. 第 0 行、第 0 列都只有 1 条路 → 一维数组初值全 1。
3. 滚动：新 dp[j] = 旧 dp[j]（从上来）+ 新 dp[j-1]（从左来），一行转移。

复杂度：时间 `O(mn)`，空间 `O(n)`。

## 为什么是它

O(mn) 时间；一维把空间压到 O(n)。组合数公式 C(m+n-2, m-1) 是 O(min(m,n)) 但有溢出风险，不背。


---

# 62 · 不同路径 · 代码注解

`中等` · 网格 DP / 一维滚动 / 计数 ｜ 华为考频 **1** ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L4** `Arrays.fill(dp, 1);`：第 0 行每格只有一条「一直向右」的路。
- **L6** `for (int j = 1; j < n; j++) {`：j 从 1 起：dp[0] 恒为 1（一直向下），不用更新。
- **L7** `dp[j] += dp[j - 1];`：等号右边旧 dp[j] 是上一行的值（从上来），dp[j-1] 是本行已更新的值（从左来）。

## 易错

内层写成倒序就变成 0-1 背包的写法；网格路径必须正序。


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

# 236 · 二叉树的最近公共祖先 · 思路讲解

`中等` · 后序递归 / LCA / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 一句话思路

> 后序递归：左右两边**各找到一个**目标，LCA 就是当前根；只有一边找到，就把那边的结果往上抛。

## 分步推导

1. 后序递归：先问左右子树「你那边找到 p/q 了吗」。
2. 两边都找到 → p、q 分居两侧，当前根就是 LCA。
3. 只有一边找到 → 两个目标都在那边（或那边只找到一个、另一个在更深处），把那边的结果原样上抛。
4. 出口三合一：null / p / q 都直接返回——遇到 p 就把它当「找到了」上抛，天然支持「p 是 q 的祖先」。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

O(n)/O(h)，一次遍历，最优。


---

# 236 · 二叉树的最近公共祖先 · 代码注解

`中等` · 后序递归 / LCA / 二叉树 ｜ 华为考频 **1** ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `if (root == null || root == p || root == q) return root;`：三合一出口：碰到目标立刻上抛，不再往下找。
- **L6** `if (left != null && right != null) return root;`：核心判断：左右各一个 → 当前根分家，即 LCA。
- **L7** `return left != null ? left : right;`：单边上抛：把找到的那个（或更深的 LCA）传上去。

## 易错

本题按节点引用比较；自测里用值唯一的树等价模拟。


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

# 148 · 排序链表 · 思路讲解

`中等` · 归并排序 / 快慢指针 / 链表 ｜ 华为考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> **归并排序**：快慢指针找中点（`prev` 记住慢指针前一位用来断链），切成两半递归排，再合并两个有序链表。

## 分步推导

1. 链表不能随机访问 → 数组快排/堆排都不方便；归并只需要「切两半 + 合并有序表」，天然适合链表。
2. 切两半靠快慢指针：fast 走两步 slow 走一步，fast 到尾时 slow 在中点；prev 记录 slow 前一位用来断链。
3. 递归排两半，再用 21 题的合并两个有序链表拼起来。
4. 合并用 dummy 头简化边界。

复杂度：时间 `O(n log n)`，空间 `O(log n)` 递归栈。

## 为什么是它

O(n log n) 时间；递归栈 O(log n)。进阶的 O(1) 空间是「自底向上归并」，代码量大，笔试不写。


---

# 148 · 排序链表 · 代码注解

`中等` · 归并排序 / 快慢指针 / 链表 ｜ 华为考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `if (head == null || head.next == null) return head;`：递归出口：空或单节点已有序。
- **L6** `prev = slow;`：没有 prev 就断不开链：prev.next = null 把左半截出来，否则无限递归。
- **L10** `prev.next = null;`：断链动作；断完 head..prev 是左半，slow..尾 是右半。
- **L18** `if (a.val <= b.val) { cur.next = a; a = a.next; }`：取等号放 a 保证稳定排序，也避免两值相等时死循环。

## 易错

快慢指针的 while 条件写成 `fast.next != null && fast.next.next != null` 也能过，但中点位置差一格，和 prev 断链要配套。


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

# 189 · 轮转数组 · 思路讲解

`中等` · 三次翻转 / 原地 / 数组 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> **三次翻转**：整体翻 → 前 k 个翻 → 剩下翻。右旋 k 位 = 把末尾 k 个搬到前面。

## 分步推导

1. 右旋 k 位 = 把末尾 k 个元素整体搬到前面。
2. 三次翻转可以做到：整体翻转后，末尾 k 个跑到了前面但内部是反的 → 再把前 k 个翻正、后 n-k 个翻正。
3. k 可能 ≥ n，先取模；k == 0 直接返回。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

O(n)/O(1)，满足原地要求，最优。


---

# 189 · 轮转数组 · 代码注解

`中等` · 三次翻转 / 原地 / 数组 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L3** `k %= nums.length;`：k = n 等于不转；不取模翻转区间会越界。
- **L5** `reverse(nums, 0, nums.length - 1);`：第一步整体翻：[1..7] → [7..1]。
- **L6** `reverse(nums, 0, k - 1);`：把搬到前面的 k 个翻回正序。
- **L7** `reverse(nums, k, nums.length - 1);`：剩下的 n-k 个也翻回正序，完成。

## 易错

翻转区间是闭区间 [lo, hi]；写成半开会把边界元素漏掉或重复。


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

# 142 · 环形链表 II · 思路讲解

`中等` · Floyd 判环 / 快慢指针 / 链表 ｜ 华为考频 — ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 一句话思路

> 快慢指针相遇后，**一个从头、一个从相遇点同速走**，再次相遇处就是环入口（Floyd 判环）。

## 分步推导

1. 第一阶段 Floyd 判环：快慢指针，快两步慢一步，有环必在环内相遇。
2. 数学结论：设头到入口 a、入口到相遇点 b、环长 c，则相遇时慢走了 a+b，快走了 a+b+kc；由 2(a+b)=a+b+kc 得 a = kc - b，即「从头走 a 步」与「从相遇点走 a 步」会同时到入口。
3. 所以第二阶段：p 从头、slow 从相遇点，同速各走一步，相遇处即入口。
4. 无环时 fast 先撞 null，返回 null。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

O(n)/O(1)，最优（哈希表法 O(n) 空间）。


---

# 142 · 环形链表 II · 代码注解

`中等` · Floyd 判环 / 快慢指针 / 链表 ｜ 华为考频 — ｜ 小米考频 **3** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L4** `while (fast != null && fast.next != null) {`：保证 fast.next.next 不 NPE；也是无环的退出条件。
- **L7** `if (slow == fast) {`：相遇 = 有环，进入第二阶段。
- **L8** `ListNode p = head;`：p 从头出发，与 slow 同速；两者再相遇就是入口。
- **L16** `return null;`：循环自然结束说明无环。

## 易错

第二阶段两个指针都只走一步；有人误让 slow 继续走两步，永远遇不上。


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

# 41 · 缺失的第一个正数 · 思路讲解

`困难` · 原地哈希 / 下标映射 / 技巧 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 一句话思路

> **原地哈希**：把值 v 换到下标 v-1 上（`while` 换到就位为止）；扫一遍，第一个 `nums[i] != i+1` 的位置就是答案。

## 分步推导

1. 答案只可能是 1..n+1（n 个格子最多装下 1..n），所以大于 n 和 ≤0 的值都是垃圾，可以无视。
2. 原地哈希：值 v 应该住在下标 v-1；用 while 把每个值换到它的家，直到当前位置已就位或值是垃圾。
3. 重复值会让交换死循环 → 条件里加 `nums[nums[i]-1] != nums[i]`：目标位置已经是正确值就不换。
4. 最后扫一遍，第一个 `nums[i] != i+1` 的位置 i+1 就是缺失的最小正数；全对则返回 n+1。

复杂度：时间 `O(n)`，空间 `O(1)`。

## 为什么是它

O(n)/O(1)，满足题目硬性要求，最优。


---

# 41 · 缺失的第一个正数 · 代码注解

`困难` · 原地哈希 / 下标映射 / 技巧 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L5** `while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {`：三个条件：值在有效范围 + 目标位置还没就位（防重复值死循环）。
- **L6** `int t = nums[nums[i] - 1];`：先存目标位置旧值；nums[i] 随后会被覆盖，索引源必须提前保存。
- **L12** `if (nums[i] != i + 1) return i + 1;`：下标 i 该住 i+1；住错了说明 i+1 缺失。
- **L14** `return n + 1;`：1..n 全在位，缺的是 n+1。

## 易错

交换写成 `nums[nums[i]-1] = nums[i]; nums[i] = ...` 直接赋值会丢值；必须用临时变量且先取目标旧值。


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

# 543 · 二叉树的直径 · 思路讲解

`简单` · 后序递归 / 边数 / 二叉树 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 一句话思路

> 和 104 同款递归，但**顺手记 `left + right`**：经过当前节点的最长路径 = 左深 + 右深（边数）。

## 分步推导

1. 直径 = 某节点左子树深度 + 右子树深度（边数）的最大值；拐弯点未知 → 每个节点都算一次。
2. 复用 104 的深度递归，在返回前顺手 best = max(best, left+right)。
3. 注意直径数边：left+right 不加 1；深度返回值才 +1。

复杂度：时间 `O(n)`，空间 `O(h)`。

## 为什么是它

O(n)/O(h)，一次遍历，最优。


---

# 543 · 二叉树的直径 · 代码注解

`简单` · 后序递归 / 边数 / 二叉树 ｜ 华为考频 — ｜ 小米考频 **1** ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L13** `best = Math.max(best, left + right);`：经过当前节点的最长路径 = 左深 + 右深（边数）。
- **L14** `return 1 + Math.max(left, right);`：返回深度（节点数口径），供父节点继续累加。

## 易错

best 初值 0 即可（单节点直径 0）；若初值 -1 会把单节点算成 -1。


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


---

# 295 · 数据流的中位数 · 思路讲解

`困难` · 对顶堆 / 设计 / 中位数 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 一句话思路

> **对顶堆**：`small` 大顶堆存较小一半、`large` 小顶堆存较大一半；保持 `small` 比 `large` 多 0 或 1 个，中位数就在堆顶。

## 分步推导

1. 中位数只关心「排序后中间一两个数」→ 不需要真排序，只要把数分成「小的一半」和「大的一半」。
2. 小的一半用大顶堆 small（堆顶是小半里最大的），大的一半用小顶堆 large（堆顶是大半里最小的）。
3. 插入三步保持平衡：先塞 small → 把 small 堆顶弹给 large（保证 small ≤ large 的划分正确）→ 若 large 比 small 多就还一个回来（保证 small 只多不少、差 ≤1）。
4. 查询：奇数个时 small 堆顶；偶数个时两堆顶平均。

复杂度：addNum `O(log n)`，findMedian `O(1)`。

## 为什么是它

addNum O(log n)、findMedian O(1)，是数据流中位数的标准最优结构。


---

# 295 · 数据流的中位数 · 代码注解

`困难` · 对顶堆 / 设计 / 中位数 ｜ 华为考频 — ｜ OD 换皮 **1** 道

## 代码（注解基于速记版，已是最优）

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

## 逐行标注

- **L2** `private final Queue<Integer> small = new PriorityQueue<>(Collections.reverseOrder());`：small 必须是**大顶堆**，否则堆顶不是小半的最大值。
- **L9** `small.offer(num);`：新数先无脑进小半。
- **L10** `large.offer(small.poll());`：立刻把小半的最大值移去大半，修正划分。
- **L11** `if (large.size() > small.size()) {`：平衡：small 允许比 large 多 1，但不允许少。
- **L18** `return (small.peek() + large.peek()) / 2.0;`：偶数取平均；/2.0 防整数除法。

## 易错

addNum 里三步顺序不能换：先平衡再插入会导致划分错乱。
