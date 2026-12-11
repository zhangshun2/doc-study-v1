class Solution {
    public int splitArray(int[] nums, int k) {
        // 先扫一遍：答案不会小于最大单元素，也不会大于整个数组的和
        int maxElement = 0;
        int totalSum = 0;
        for (int value : nums) {
            maxElement = Math.max(maxElement, value);
            totalSum += value;
        }

        // 在 [maxElement, totalSum] 里二分最小的「可行段和上界」
        int low = maxElement;
        int high = totalSum;
        while (low < high) {
            int limit = low + (high - low) / 2;
            // 这个上界能切成不超过 k 段，说明答案不会比 limit 更大
            if (canSplit(nums, limit, k)) {
                high = limit;
            } else {
                // 切不出来，说明上界必须再放大
                low = limit + 1;
            }
        }
        // 此时 low == high，就是最小的可行上界
        return low;
    }

    // 判定：段和上界为 limit 时，从左往右贪心，最少需要几段
    private boolean canSplit(int[] nums, int limit, int k) {
        int partCount = 1;
        int currentSum = 0;
        for (int value : nums) {
            if (currentSum + value > limit) {
                // 当前段塞不下这个数，只能在这里切一刀，让它自己开一段
                partCount++;
                currentSum = value;
            } else {
                // 还塞得下就继续累加：段数越少，越容易满足「不超过 k 段」
                currentSum += value;
            }
        }
        return partCount <= k;
    }
}