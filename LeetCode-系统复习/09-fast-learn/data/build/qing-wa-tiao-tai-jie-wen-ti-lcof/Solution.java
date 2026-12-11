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