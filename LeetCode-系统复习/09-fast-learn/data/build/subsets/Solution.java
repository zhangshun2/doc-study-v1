import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        // 结果集先放入空子集：它代表「一个都不选」，是所有子集的种子
        List<List<Integer>> result = new ArrayList<List<Integer>>();
        List<Integer> emptySubset = new ArrayList<Integer>();
        result.add(emptySubset);

        // 每处理一个元素，已有子集数量就翻一倍，最终正好 2^n 个
        for (int value : nums) {
            // 先固定「老子集」的个数：本轮只复制这一批，新追加的不能被再复制
            int oldCount = result.size();

            for (int index = 0; index < oldCount; index++) {
                // 复制一份老自己，这样才不会改动 result 里已有的那个子集
                List<Integer> newSubset = new ArrayList<Integer>(result.get(index));
                // 把当前元素接到副本末尾，就得到一个「选了 value」的新子集
                newSubset.add(value);
                // 老子集不动，新子集直接追加到 result 尾部
                result.add(newSubset);
            }
        }

        return result;
    }
}