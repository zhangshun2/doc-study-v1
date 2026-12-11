class Solution {
    public boolean canJump(int[] nums) {
        int lastIndex = nums.length - 1;
        // farthest：所有已经站过的位置合起来，最远能到达的下标
        int farthest = 0;

        for (int position = 0; position < nums.length; position++) {
            // 当前位置已经超出可达范围，说明中间断档，它和它后面的下标永远到不了
            if (position > farthest) {
                return false;
            }

            // 站在当前位置能跳到的最远处，比记录更远就刷新
            int reach = position + nums[position];
            if (reach > farthest) {
                farthest = reach;
            }

            // 最远可达下标已经盖住终点，不必再看后面的数
            if (farthest >= lastIndex) {
                return true;
            }
        }

        return true;
    }
}