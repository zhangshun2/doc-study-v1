class Solution {
    public int climbStairs(int n) {
        // 只有 1 阶或 2 阶时，方法数正好等于阶数，直接返回
        if (n <= 2) {
            return n;
        }
        // prevTwo 记住「走到上两阶」的方法数，prevOne 记住「走到上一阶」的方法数
        int prevTwo = 1;
        int prevOne = 2;
        // 从第 3 阶开始往上推，每一阶 = 上一阶的方法数 + 上两阶的方法数
        for (int step = 3; step <= n; step++) {
            int current = prevOne + prevTwo;
            // 两个变量整体前移一格，让下一轮循环能拿到最新的前两阶
            prevTwo = prevOne;
            prevOne = current;
        }
        // 循环结束时 prevOne 正好是走到第 n 阶的方法数
        return prevOne;
    }
}