class Solution {
    public int jump(int[] nums) {
        int length = nums.length;
        int jumpCount = 0;

        // currentEnd：当前这一跳最远能落到的下标，也就是「本层」的右边界
        int currentEnd = 0;
        // farthest：从本层任意一个落脚点再跳一次，最远能到的下标，也就是「下一层」的右边界
        int farthest = 0;

        // 只扫到倒数第二个下标：人已经站在终点时不需要再跳，扫到终点会多算一次
        for (int index = 0; index < length - 1; index++) {
            // 先算出从当前位置再跳一步能到哪，用更远的那个来撑大下一层
            int reach = index + nums[index];
            if (reach > farthest) {
                farthest = reach;
            }

            // 走到了本层的最右端：本层所有落脚点都试过了，必须正式起跳一次
            if (index == currentEnd) {
                jumpCount++;
                // 起跳后本层变成下一层，边界换成刚才收集到的最远处
                currentEnd = farthest;
            }
        }

        return jumpCount;
    }
}