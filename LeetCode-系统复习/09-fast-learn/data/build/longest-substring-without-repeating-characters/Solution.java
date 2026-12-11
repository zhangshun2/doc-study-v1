import java.util.Arrays;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        // 记录每个字符上一次出现的下标，-1 表示还没出现过
        int[] lastIndex = new int[128];
        Arrays.fill(lastIndex, -1);

        int windowStart = 0;   // 当前窗口的左边界
        int maxLength = 0;     // 历史最长无重复子串长度

        for (int right = 0; right < s.length(); right++) {
            char currentChar = s.charAt(right);

            // 这个字符在窗口内出现过，左边界必须跳到它上次出现位置的后一位
            if (lastIndex[currentChar] >= windowStart) {
                windowStart = lastIndex[currentChar] + 1;
            }

            // 记录该字符最新出现的位置
            lastIndex[currentChar] = right;

            // 用当前窗口长度挑战最大值
            int currentLength = right - windowStart + 1;
            if (currentLength > maxLength) {
                maxLength = currentLength;
            }
        }

        return maxLength;
    }
}