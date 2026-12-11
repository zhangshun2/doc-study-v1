import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Solution {
    public int leastBricks(List<List<Integer>> wall) {
        // 键：缝隙的位置（从行首到该缝隙的砖宽前缀和）；值：有多少行在这个位置有缝
        Map<Integer, Integer> gapCount = new HashMap<Integer, Integer>();
        int maxGapCount = 0;

        for (List<Integer> row : wall) {
            // 每换一行，坐标都要从 0 重新开始累加
            int prefixWidth = 0;

            // 最后一块砖的右边界是整面墙的右边缘，不算可穿过的缝隙，所以要减 1
            for (int index = 0; index < row.size() - 1; index++) {
                prefixWidth += row.get(index);

                // 这个位置又被一行的缝隙命中，计数加一
                int currentCount = gapCount.getOrDefault(prefixWidth, 0) + 1;
                gapCount.put(prefixWidth, currentCount);

                // 缝隙对齐得越多，这条竖线穿过的砖越少，随时记录最大值
                if (currentCount > maxGapCount) {
                    maxGapCount = currentCount;
                }
            }
        }

        // 每行原本都要被穿一块砖，落在缝隙上的那些行可以躲过去
        return wall.size() - maxGapCount;
    }
}