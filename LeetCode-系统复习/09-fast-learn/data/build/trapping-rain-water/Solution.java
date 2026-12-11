class Solution {
    public int trap(int[] height) {
        int left = 0;                 // 左指针
        int right = height.length - 1; // 右指针
        int leftMax = 0;              // 左指针扫过的最高柱子
        int rightMax = 0;             // 右指针扫过的最高柱子
        int water = 0;                // 累计接到的水量

        while (left < right) {
            // 谁矮就结算谁：矮的那一侧，天花板已经由对面的大柱子保证了
            if (height[left] < height[right]) {
                // 更新左侧天花板：它只可能被当前柱子抬高
                if (height[left] > leftMax) {
                    leftMax = height[left];
                } else {
                    // 当前柱子比左侧天花板矮，它上面一定能存住差值这么多水
                    water += leftMax - height[left];
                }
                left++;
            } else {
                if (height[right] > rightMax) {
                    rightMax = height[right];
                } else {
                    water += rightMax - height[right];
                }
                right--;
            }
        }

        return water;
    }
}