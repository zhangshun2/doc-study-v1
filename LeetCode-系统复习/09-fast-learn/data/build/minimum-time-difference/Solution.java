import java.util.List;
import java.util.Arrays;

class Solution {
    public int findMinDifference(List<String> timePoints) {
        int n = timePoints.size();
        // 抽屉原理：一天只有 1440 分钟，超过 1440 个时刻必有重复，答案只能是 0
        if (n > 1440) {
            return 0;
        }
        // 先把每个 "HH:MM" 统一换成「一天中的第几分钟」，后面的比较就全是整数比较
        int[] minuteOfDay = new int[n];
        for (int i = 0; i < n; i++) {
            String time = timePoints.get(i);
            int hour = Integer.parseInt(time.substring(0, 2));
            int minute = Integer.parseInt(time.substring(3));
            minuteOfDay[i] = hour * 60 + minute;
        }
        // 排序后，最小差一定出现在相邻两项之间，不用两两配对
        Arrays.sort(minuteOfDay);
        // 先处理跨午夜的那一份：最晚的时刻绕回次日最早的时刻
        int minDiff = minuteOfDay[0] + 1440 - minuteOfDay[n - 1];
        // 再扫一遍白天的相邻两项，随时更新最小值
        for (int i = 1; i < n; i++) {
            int diff = minuteOfDay[i] - minuteOfDay[i - 1];
            if (diff < minDiff) {
                minDiff = diff;
            }
        }
        return minDiff;
    }
}