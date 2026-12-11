class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int n = nums.length;
        int left = 0;
        int windowSum = 0;
        // 哨兵值 n + 1：比任何合法长度都大，同时方便最后判断「无解」
        int minLength = n + 1;

        for (int right = 0; right < n; right++) {
            // 第一步：右指针吃进一个新元素，窗口变长
            windowSum += nums[right];

            // 第二步：只要窗口还达标，就不断往右挪左边界，逼出以 right 结尾的最短窗口
            while (windowSum >= target) {
                int currentLength = right - left + 1;
                if (currentLength < minLength) {
                    minLength = currentLength;
                }
                // 先记长度再缩窗口，顺序不能反
                windowSum -= nums[left];
                left++;
            }
        }

        // 第三步：一次都没达标过，minLength 还是哨兵值，按题意返回 0
        if (minLength == n + 1) {
            return 0;
        }
        return minLength;
    }
}