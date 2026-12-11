class Solution {
    public int search(int[] nums, int target) {
        // 左右指针圈定「答案可能还在」的闭区间 [left, right]
        int left = 0;
        int right = nums.length - 1;

        // 区间还没变空，就一直缩小区间
        while (left <= right) {
            // 取中点，用减法形式防止 left + right 相加溢出
            int middle = left + (right - left) / 2;

            if (nums[middle] == target) {
                // 中点正好命中，直接返回下标
                return middle;
            }

            if (nums[middle] < target) {
                // 中点太小，答案只可能在右半边，左边界跳到 middle + 1
                left = middle + 1;
            } else {
                // 中点太大，答案只可能在左半边，右边界跳到 middle - 1
                right = middle - 1;
            }
        }

        // 区间被缩空还没命中，说明 target 不存在
        return -1;
    }
}