import java.util.Arrays;

class Solution {
    public int threeSumClosest(int[] nums, int target) {
        // 排序：只有有序，才能靠「移动哪个指针」确定地把和调大或调小
        Arrays.sort(nums);
        int length = nums.length;

        // 初值直接取前三个数之和，天然是合法三元组，避免 MAX_VALUE 参与绝对值运算溢出
        int bestSum = nums[0] + nums[1] + nums[2];

        // 固定第一个数，后两个数在它右侧区间里用左右指针夹逼
        for (int first = 0; first < length - 2; first++) {
            int left = first + 1;
            int right = length - 1;

            // 每轮用当前 (left, right) 组成一个三元组，判断完只移动一个指针
            while (left < right) {
                int currentSum = nums[first] + nums[left] + nums[right];

                // 命中 target 时距离已是 0，不可能更近，直接收工
                if (currentSum == target) {
                    return target;
                }

                // 谁离 target 更近就留下谁，记录当前全局最优
                int currentDistance = Math.abs(currentSum - target);
                int bestDistance = Math.abs(bestSum - target);
                if (currentDistance < bestDistance) {
                    bestSum = currentSum;
                }

                // 和偏小：right 再往左只会更小，这一整批候选作废，改让 left 右移换大数
                if (currentSum < target) {
                    left++;
                } else {
                    // 和偏大：left 再往右只会更大，这一整批候选作废，改让 right 左移换小数
                    right--;
                }
            }
        }

        return bestSum;
    }
}