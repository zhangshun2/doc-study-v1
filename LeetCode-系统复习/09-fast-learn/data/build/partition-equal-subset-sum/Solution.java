class Solution {
    public boolean canPartition(int[] nums) {
        int totalSum = 0;
        for (int position = 0; position < nums.length; position++) {
            totalSum += nums[position];
        }

        // 总和是奇数，两个整数子集的和不可能相等，直接否掉
        if (totalSum % 2 != 0) {
            return false;
        }

        int target = totalSum / 2;

        // reachable[sum] 表示：只从已经处理过的数字里挑，能否恰好凑出 sum
        boolean[] reachable = new boolean[target + 1];
        // 一个数都不选就能凑出 0，这是整张表的唯一出发点
        reachable[0] = true;

        for (int position = 0; position < nums.length; position++) {
            int currentValue = nums[position];
            // 倒序扫描：读到的一定是本轮还没被改过的旧状态，保证每个数字只用一次
            for (int sum = target; sum >= currentValue; sum--) {
                if (reachable[sum - currentValue]) {
                    reachable[sum] = true;
                }
            }
        }

        return reachable[target];
    }
}