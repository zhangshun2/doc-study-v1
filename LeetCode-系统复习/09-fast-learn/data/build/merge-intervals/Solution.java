import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

class Solution {
    public int[][] merge(int[][] intervals) {
        // 先按左端点升序排队，排完序重叠的区间一定挨在一起
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));

        List<int[]> merged = new ArrayList<>();
        // 当前正在「长大」的区间，先拿第一个当起点
        int currentStart = intervals[0][0];
        int currentEnd = intervals[0][1];

        for (int i = 1; i < intervals.length; i++) {
            int nextStart = intervals[i][0];
            int nextEnd = intervals[i][1];

            // 左端点没超过当前右端点，说明有重叠，右端点取更大的那个
            if (nextStart <= currentEnd) {
                if (nextEnd > currentEnd) {
                    currentEnd = nextEnd;
                }
            } else {
                // 接不上了，当前区间封口收进结果，再让下一个区间当新的开始
                merged.add(new int[]{currentStart, currentEnd});
                currentStart = nextStart;
                currentEnd = nextEnd;
            }
        }

        // 最后一个区间在循环里没机会封口，循环结束后补上
        merged.add(new int[]{currentStart, currentEnd});

        // 把 List 一次性倒进二维数组返回
        int[][] result = new int[merged.size()][];
        for (int i = 0; i < merged.size(); i++) {
            result[i] = merged.get(i);
        }
        return result;
    }
}