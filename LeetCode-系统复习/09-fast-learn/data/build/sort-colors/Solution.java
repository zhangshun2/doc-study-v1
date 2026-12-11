class Solution {
    public void sortColors(int[] nums) {
        int length = nums.length;

        // zeroEnd：它左边（不含）全是已经归位的 0
        int zeroEnd = 0;
        // twoStart：它右边（不含）全是已经归位的 2
        int twoStart = length - 1;
        // current：当前正在检查的位置，它左边是已处理好的 0 和 1
        int current = 0;

        // 只扫到 twoStart 为止：右边已经是 2，不必再看，否则会把归位好的 2 又换回来
        while (current <= twoStart) {
            if (nums[current] == 0) {
                // 0 要归到左区：和左区边界交换
                // 换过来的值来自 [zeroEnd, current-1]，这段只可能是 1（或者就是自己）
                // 所以交换后 current 可以放心前进
                swap(nums, current, zeroEnd);
                zeroEnd++;
                current++;
            } else if (nums[current] == 2) {
                // 2 要归到右区：和右区边界交换
                // 换过来的是还没检查过的值，必须留在原位再判断一次，所以 current 不能动
                swap(nums, current, twoStart);
                twoStart--;
            } else {
                // 是 1：本来就应该待在中间区，直接跳过
                current++;
            }
        }
    }

    // 交换两个下标上的值，单独抽出来是为了让主循环一眼看清「谁换到哪」
    private void swap(int[] nums, int left, int right) {
        int temp = nums[left];
        nums[left] = nums[right];
        nums[right] = temp;
    }
}