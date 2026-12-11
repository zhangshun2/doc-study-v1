class Solution {
    public int maxSubArray(int[] nums) {
        // 以当前位置结尾的最大和，先假设只有第一个元素
        int currentSum = nums[0];
        // 全局见过的最好答案，子数组至少含一个元素，故也用第一个元素初始化
        int bestSum = nums[0];

        // 从第二个元素开始，每次选择「接在前一段后面」还是「自己单独重开」
        for (int i = 1; i < nums.length; i++) {
            int extendSum = currentSum + nums[i];
            // 接上之后比单干更小，说明前面的前缀是拖累，直接丢掉
            if (extendSum > nums[i]) {
                currentSum = extendSum;
            } else {
                currentSum = nums[i];
            }

            // 以这个位置结尾的最优值可能就是全局最优，随时刷新答案
            if (currentSum > bestSum) {
                bestSum = currentSum;
            }
        }

        return bestSum;
    }
}