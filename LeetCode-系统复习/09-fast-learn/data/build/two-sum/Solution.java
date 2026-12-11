import java.util.HashMap;
import java.util.Map;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        // 键是已经扫过的数字，值是它在原数组里的下标
        Map<Integer, Integer> indexByValue = new HashMap<Integer, Integer>();

        for (int i = 0; i < nums.length; i++) {
            int current = nums[i];
            int needed = target - current;

            // 先查：看需要的搭档是否在前面出现过，出现就凑齐了
            Integer partnerIndex = indexByValue.get(needed);
            if (partnerIndex != null) {
                return new int[]{partnerIndex, i};
            }

            // 后存：把当前数字登记进表，留给后面的元素来配
            indexByValue.put(current, i);
        }

        // 题目保证有唯一答案，这里只是兜底
        return new int[0];
    }
}