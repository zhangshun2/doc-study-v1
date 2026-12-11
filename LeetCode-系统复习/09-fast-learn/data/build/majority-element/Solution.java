class Solution {
    public int majorityElement(int[] nums) {
        int candidate = nums[0];  // 当前候选人
        int votes = 0;            // 候选人当前的票数（可理解为「剩余兵力」）

        for (int num : nums) {
            if (votes == 0) {
                // 之前的人马已经抵消光了，换成当前这个当候选人
                candidate = num;
                votes = 1;
            } else if (num == candidate) {
                // 自己人，票数加一
                votes++;
            } else {
                // 异己，一换一抵消
                votes--;
            }
        }

        return candidate;
    }
}