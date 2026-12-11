class Solution {
    public int[] searchRange(int[] nums, int target) {
        int start = firstAtLeast(nums, target);
        // 下界越界，或下界位置上的值不是 target，说明 target 根本不存在
        if (start == nums.length || nums[start] != target) {
            return new int[] {-1, -1};
        }
        // 第一个 >= target+1 的位置再往左一格，就是最后一个 target
        int end = firstAtLeast(nums, target + 1) - 1;
        return new int[] {start, end};
    }

    // 返回第一个满足 nums[index] >= bound 的下标；全都不满足就返回 nums.length
    private int firstAtLeast(int[] nums, int bound) {
        int left = 0;
        int right = nums.length;
        // 答案始终落在左闭右开区间 [left, right) 里
        while (left < right) {
            int middle = left + (right - left) / 2;
            if (nums[middle] < bound) {
                // 这个位置太小，连它带左边一起排除
                left = middle + 1;
            } else {
                // 这个位置可能是答案，只丢弃它右边，保留它继续往左找
                right = middle;
            }
        }
        return left;
    }
}