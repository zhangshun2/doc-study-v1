import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> result = new ArrayList<>();
        List<Integer> path = new ArrayList<>();

        backtrack(candidates, target, 0, path, result);
        return result;
    }

    /**
     * @param startIndex 本层允许使用的最小下标，保证组合按非递减顺序生成，天然去重
     * @param remaining  还差多少才能凑到 target
     */
    private void backtrack(int[] candidates, int remaining, int startIndex,
                           List<Integer> path, List<List<Integer>> result) {
        // 刚好凑够，当前路径就是一个合法组合
        if (remaining == 0) {
            result.add(new ArrayList<>(path));
            return;
        }

        for (int i = startIndex; i < candidates.length; i++) {
            // 当前数已经比剩余的还大，加上它必然超过 target，直接跳过
            if (candidates[i] > remaining) {
                continue;
            }

            // 选择当前数
            path.add(candidates[i]);

            // 注意下一层仍然从 i 开始，因为同一个数可以重复使用
            backtrack(candidates, remaining - candidates[i], i, path, result);

            // 回退现场，换下一个候选
            path.remove(path.size() - 1);
        }
    }
}