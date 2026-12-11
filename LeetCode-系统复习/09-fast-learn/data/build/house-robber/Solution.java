class Solution {
    public int rob(int[] nums) {
        // prevTwo：只考虑「当前房往前数第二间」为止，能偷到的最大金额
        int prevTwo = 0;
        // prevOne：只考虑「当前房往前数第一间」为止，能偷到的最大金额
        int prevOne = 0;

        for (int house = 0; house < nums.length; house++) {
            // 选择一：不偷当前房，答案原封不动继承上一间的最优值
            int skipCurrent = prevOne;
            // 选择二：偷当前房，那么前一间必须放弃，只能接上上间的最优值
            int takeCurrent = prevTwo + nums[house];
            // 两者取大，就是「考虑到当前房为止」的最大金额
            int bestNow = Math.max(skipCurrent, takeCurrent);
            // 窗口整体右移一格：旧的 prevOne 降级为 prevTwo，bestNow 升为 prevOne
            prevTwo = prevOne;
            prevOne = bestNow;
        }
        // 循环结束后 prevOne 才代表「考虑到最后一间房」的答案
        return prevOne;
    }
}