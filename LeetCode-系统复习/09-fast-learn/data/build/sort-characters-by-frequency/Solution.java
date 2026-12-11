import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

class Solution {
    public String frequencySort(String s) {
        // 第一步：统计每个字符出现了多少次（ASCII 128 个格子够用：大小写字母 + 数字）
        final int[] freq = new int[128];
        for (int idx = 0; idx < s.length(); idx++) {
            char current = s.charAt(idx);
            freq[current] = freq[current] + 1;
        }

        // 第二步：把出现过的字符单独挑出来，没出现过的不用管
        List<Character> distinctChars = new ArrayList<Character>();
        for (int code = 0; code < 128; code++) {
            if (freq[code] > 0) {
                distinctChars.add((char) code);
            }
        }

        // 第三步：按出现次数从大到小排序；次数相同按字符编码升序，只为让输出稳定
        Collections.sort(distinctChars, new Comparator<Character>() {
            @Override
            public int compare(Character first, Character second) {
                if (freq[first] != freq[second]) {
                    return freq[second] - freq[first];
                }
                return first - second;
            }
        });

        // 第四步：按排好的顺序，每个字符重复写它的出现次数
        StringBuilder result = new StringBuilder();
        for (int idx = 0; idx < distinctChars.size(); idx++) {
            char current = distinctChars.get(idx);
            int times = freq[current];
            for (int repeat = 0; repeat < times; repeat++) {
                result.append(current);
            }
        }
        return result.toString();
    }
}