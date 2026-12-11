import java.util.HashMap;
import java.util.Map;

class Solution {
    public int subarraySum(int[] nums, int k) {
        // prefixCount 记录「每个前缀和」一共出现过几次
        Map<Integer, Integer> prefixCount = new HashMap<>();

        // 预置空前缀和 0：让「从下标 0 开始的子数组」也能被查到
        prefixCount.put(0, 1);

        int prefixSum = 0;
        int answer = 0;

        for (int value : nums) {
            // 把当前元素并入前缀和，此时 prefixSum 表示「以当前位置结尾」的前缀和
            prefixSum = prefixSum + value;

            // 若之前有前缀和等于 prefixSum - k，两者之间那段子数组的和就正好是 k
            int need = prefixSum - k;
            if (prefixCount.containsKey(need)) {
                answer = answer + prefixCount.get(need);
            }

            // 登记当前前缀和，供它右边的位置以后使用
            if (prefixCount.containsKey(prefixSum)) {
                prefixCount.put(prefixSum, prefixCount.get(prefixSum) + 1);
            } else {
                prefixCount.put(prefixSum, 1);
            }
        }

        return answer;
    }
}