import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        List<Integer> answer = new ArrayList<Integer>();
        int sLength = s.length();
        int pLength = p.length();

        // 第一步：p 比 s 还长，不可能存在等长的异位词子串，直接返回空表
        if (sLength < pLength) {
            return answer;
        }

        // needCount：p 里每个字母需要几个；windowCount：当前窗口里每个字母已经放了几个
        int[] needCount = new int[26];
        int[] windowCount = new int[26];

        // 第二步：把 p 的字母需求统计出来，作为整道题的判断标准
        for (int index = 0; index < pLength; index++) {
            int charIndex = p.charAt(index) - 'a';
            needCount[charIndex]++;
        }

        int left = 0;
        for (int right = 0; right < sLength; right++) {
            int rightChar = s.charAt(right) - 'a';

            // 第三步：右端吞进一个新字母
            windowCount[rightChar]++;

            // 第四步：新进来的字母可能超量（p 里没有的字母需求量是 0，一进来就超量），
            // 所以从左边不停吐字母，直到这个字母不再超量为止。
            // 吐完以后，窗口里任何字母都不会比 p 里更多。
            while (windowCount[rightChar] > needCount[rightChar]) {
                int leftChar = s.charAt(left) - 'a';
                windowCount[leftChar]--;
                left++;
            }

            // 第五步：窗口长度正好等于 p 的长度，而此时又没有字母超量，
            // 说明 26 个字母的个数全部恰好相等，这就是一个异位词子串
            if (right - left + 1 == pLength) {
                answer.add(left);
            }
        }

        return answer;
    }
}