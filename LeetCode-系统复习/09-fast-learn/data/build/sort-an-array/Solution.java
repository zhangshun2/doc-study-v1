class Solution {
    public int[] sortArray(int[] nums) {
        // 空数组或只有一个元素，本身就有序，直接返回
        if (nums == null || nums.length < 2) {
            return nums;
        }
        // 辅助数组在入口只开一次，递归过程中全程复用，避免每层都 new
        int[] buffer = new int[nums.length];
        mergeSort(nums, buffer, 0, nums.length - 1);
        return nums;
    }

    // 把 nums[left..right] 这一段排成升序
    private void mergeSort(int[] nums, int[] buffer, int left, int right) {
        // 区间里只剩一个元素，天然有序，递归到底就该返回
        if (left >= right) {
            return;
        }
        int mid = left + (right - left) / 2;
        // 先把左半段排好
        mergeSort(nums, buffer, left, mid);
        // 再把右半段排好
        mergeSort(nums, buffer, mid + 1, right);
        // 两半各自有序了，现在把它们合并成一个有序区间
        merge(nums, buffer, left, mid, right);
    }

    // 合并 nums[left..mid] 和 nums[mid+1..right] 两个有序段
    private void merge(int[] nums, int[] buffer, int left, int mid, int right) {
        // 先把整段拷进辅助数组：后面从 buffer 读、往 nums 写，才不会覆盖还没读的数据
        for (int index = left; index <= right; index++) {
            buffer[index] = nums[index];
        }

        int leftPointer = left;      // 左半段下一个待取元素的位置
        int rightPointer = mid + 1;  // 右半段下一个待取元素的位置
        int writeIndex = left;       // nums 里下一个要填的位置

        // 两个指针各扫一遍，每次挑较小的那个写回去
        while (leftPointer <= mid && rightPointer <= right) {
            // 相等时先取左边，排序才是稳定的
            if (buffer[leftPointer] <= buffer[rightPointer]) {
                nums[writeIndex] = buffer[leftPointer];
                leftPointer++;
            } else {
                nums[writeIndex] = buffer[rightPointer];
                rightPointer++;
            }
            writeIndex++;
        }

        // 右半段先取完，左半段剩下的元素直接接上
        while (leftPointer <= mid) {
            nums[writeIndex] = buffer[leftPointer];
            leftPointer++;
            writeIndex++;
        }

        // 左半段先取完，右半段剩下的元素直接接上
        while (rightPointer <= right) {
            nums[writeIndex] = buffer[rightPointer];
            rightPointer++;
            writeIndex++;
        }
    }
}