import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        // 先排序：有序后才能用双指针，也才能靠"相邻相等就跳过"去除重复三元组
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();

        // 第一层循环固定三元组里最小的那个数，要给后面两个位置留够空间
        for (int first = 0; first < nums.length - 2; first++) {
            // 排序后连最小的数都大于 0，后面只会更大，再找也不可能凑出 0
            if (nums[first] > 0) {
                break;
            }
            // 同一个数值只当一次开头，否则会产出完全相同的三元组
            if (first > 0 && nums[first] == nums[first - 1]) {
                continue;
            }

            // 双指针在 first 右边的区间里找两个数，使两数之和等于 target
            int left = first + 1;
            int right = nums.length - 1;
            int target = -nums[first];

            while (left < right) {
                int pairSum = nums[left] + nums[right];
                if (pairSum == target) {
                    // 凑齐一组解，按小到大的顺序放进结果
                    List<Integer> triple = new ArrayList<>();
                    triple.add(nums[first]);
                    triple.add(nums[left]);
                    triple.add(nums[right]);
                    result.add(triple);

                    // 左指针跳过值相同的元素，否则同一组解会被再次记录
                    while (left < right && nums[left] == nums[left + 1]) {
                        left++;
                    }
                    // 右指针同样跳过值相同的元素
                    while (left < right && nums[right] == nums[right - 1]) {
                        right--;
                    }
                    // 两侧同时内收，进入下一组真正不同的候选
                    left++;
                    right--;
                } else if (pairSum < target) {
                    // 两数之和偏小，只能把左指针右移把和顶大
                    left++;
                } else {
                    // 两数之和偏大，只能把右指针左移把和压小
                    right--;
                }
            }
        }
        return result;
    }
}