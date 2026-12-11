class Solution {
    public int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];

        // 第一遍：answer[i] 先存「i 左边所有数的乘积」
        // 最左边没有左邻居，按乘法单位元填 1
        answer[0] = 1;
        for (int i = 1; i < n; i++) {
            answer[i] = answer[i - 1] * nums[i - 1];
        }

        // 第二遍：从右往左，用 rightProduct 滚动维护「i 右边所有数的乘积」
        int rightProduct = 1;
        for (int i = n - 1; i >= 0; i--) {
            answer[i] = answer[i] * rightProduct;
            // 更新右边乘积，供下一个（更靠左的）位置使用
            rightProduct = rightProduct * nums[i];
        }

        return answer;
    }
}