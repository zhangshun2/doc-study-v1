import java.util.Arrays;
import java.util.Comparator;

class Solution {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int jobCount = startTime.length;

        // 把三份信息合成一个二维数组，方便按结束时间整体排序
        int[][] jobs = new int[jobCount][3];
        for (int index = 0; index < jobCount; index++) {
            jobs[index][0] = startTime[index];
            jobs[index][1] = endTime[index];
            jobs[index][2] = profit[index];
        }

        // 按结束时间升序排：dp 从左往右推时，前面的工作一定更早结束
        Arrays.sort(jobs, new Comparator<int[]>() {
            public int compare(int[] first, int[] second) {
                return Integer.compare(first[1], second[1]);
            }
        });

        // 单独抽出结束时间数组，供二分查找复用
        int[] sortedEnd = new int[jobCount];
        for (int index = 0; index < jobCount; index++) {
            sortedEnd[index] = jobs[index][1];
        }

        // dp[i] 表示只看前 i 份工作（下标 0..i-1）能拿到的最多报酬
        int[] dp = new int[jobCount + 1];
        dp[0] = 0; // 一份都不做，报酬为 0

        for (int i = 1; i <= jobCount; i++) {
            int currentStart = jobs[i - 1][0];
            int currentProfit = jobs[i - 1][2];

            // 在前 i-1 份工作里二分，找出最后一个结束时间 <= 当前开始时间的位置
            int compatibleCount = countEndAtMost(sortedEnd, currentStart, i - 1);

            // 方案一：不做第 i 份，沿用前 i-1 份的最优值
            int skipProfit = dp[i - 1];
            // 方案二：做第 i 份，再接上所有能在它开始前结束的工作
            int takeProfit = dp[compatibleCount] + currentProfit;

            // 两种方案取大，写入前 i 份工作的答案
            dp[i] = Math.max(skipProfit, takeProfit);
        }

        return dp[jobCount];
    }

    // 只在 sortedEnd 的前 limit 个元素里找：最多能接上几份工作
    private int countEndAtMost(int[] sortedEnd, int targetStart, int limit) {
        int left = 0;
        int right = limit; // 左闭右开区间 [left, right)
        while (left < right) {
            int middle = left + (right - left) / 2;
            if (sortedEnd[middle] <= targetStart) {
                left = middle + 1; // 这一份能接上，继续往右找
            } else {
                right = middle; // 这一份结束太晚，往左收缩
            }
        }
        return left; // left 恰好是能接上的工作数量
    }
}