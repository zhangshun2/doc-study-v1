import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        boolean[] used = new boolean[nums.length];

        // 从空排列出发，一层一层往后填数
        backtrack(nums, used, path, result);
        return result;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> path, List<List<Integer>> result) {
        // 已经填满 n 位，说明凑出一个完整排列，复制一份收进结果
        if (path.size() == nums.length) {
            result.add(new ArrayList<>(path));
            return;
        }

        // 这一位依次尝试每个还没用过的数
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) {
                continue;
            }

            // 做出选择：把这个数标记为已用，并放进当前路径
            used[i] = true;
            path.add(nums[i]);

            // 带着这个选择去填下一位
            backtrack(nums, used, path, result);

            // 撤销选择：把这一位腾出来，换下一个数再试
            path.remove(path.size() - 1);
            used[i] = false;
        }
    }
}