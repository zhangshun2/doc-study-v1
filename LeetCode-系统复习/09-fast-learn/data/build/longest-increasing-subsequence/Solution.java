class Solution {
    public int lengthOfLIS(int[] nums) {
        // tails[k] 含义：所有长度为 k+1 的递增子序列中，最小的那个结尾值
        int[] tails = new int[nums.length];
        int length = 0;

        for (int index = 0; index < nums.length; index++) {
            int current = nums[index];

            // 在 tails 的有效区间 [0, length) 里二分，找第一个大于等于 current 的位置
            int left = 0;
            int right = length;
            while (left < right) {
                int mid = left + (right - left) / 2;
                if (tails[mid] < current) {
                    // 中间值还小，说明目标位置在右半边
                    left = mid + 1;
                } else {
                    // 中间值已经够大，目标位置可能就是 mid，也可能更左
                    right = mid;
                }
            }

            // 用更小的结尾覆盖旧结尾：长度不变，但后续更容易接上新数字
            tails[left] = current;

            // left 落在有效区间末尾，说明 current 比所有结尾都大，可以接出更长的序列
            if (left == length) {
                length = length + 1;
            }
        }

        return length;
    }
}