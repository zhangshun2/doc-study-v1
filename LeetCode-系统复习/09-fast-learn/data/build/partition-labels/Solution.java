import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<Integer> partitionLabels(String s) {
        // 第一步：记录每个字母最后一次出现的下标
        int[] lastIndex = new int[26];
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            lastIndex[c - 'a'] = i;
        }

        List<Integer> result = new ArrayList<>();

        int segmentStart = 0;   // 当前段的起始下标
        int segmentEnd = 0;     // 当前段必须延伸到的位置

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int currentLast = lastIndex[c - 'a'];

            // 当前字母的最后位置更靠后，段就必须延长
            if (currentLast > segmentEnd) {
                segmentEnd = currentLast;
            }

            // 已经走到段的右边界，说明这一段内所有字母都不会再出现，可以切了
            if (i == segmentEnd) {
                result.add(segmentEnd - segmentStart + 1);
                segmentStart = i + 1;
            }
        }

        return result;
    }
}