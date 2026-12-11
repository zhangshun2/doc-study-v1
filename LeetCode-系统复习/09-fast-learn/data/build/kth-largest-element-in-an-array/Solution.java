import java.util.Random;

class Solution {
    private final Random random = new Random();

    public int findKthLargest(int[] nums, int k) {
        // 第 k 大 = 升序排列后下标为 n-k 的元素
        int targetIndex = nums.length - k;

        int left = 0;
        int right = nums.length - 1;

        while (left < right) {
            int pivotIndex = partition(nums, left, right);

            if (pivotIndex == targetIndex) {
                break;
            } else if (pivotIndex < targetIndex) {
                // 目标在右半边，左半边可以整块丢掉
                left = pivotIndex + 1;
            } else {
                // 目标在左半边，右半边可以整块丢掉
                right = pivotIndex - 1;
            }
        }

        return nums[targetIndex];
    }

    /**
     * 以 nums[right] 为基准做划分：比基准小的放左边，比基准大的放右边。
     * 返回基准最终落到的下标。
     */
    private int partition(int[] nums, int left, int right) {
        // 随机挑一个位置和 right 交换，避免有序输入退化成 O(n^2)
        int randomIndex = left + random.nextInt(right - left + 1);
        swap(nums, randomIndex, right);

        int pivotValue = nums[right];
        int storeIndex = left;

        for (int i = left; i < right; i++) {
            if (nums[i] < pivotValue) {
                swap(nums, storeIndex, i);
                storeIndex++;
            }
        }

        // 基准放到分界处，左边全比它小，右边全不比它小
        swap(nums, storeIndex, right);
        return storeIndex;
    }

    private void swap(int[] nums, int i, int j) {
        int temp = nums[i];
        nums[i] = nums[j];
        nums[j] = temp;
    }
}