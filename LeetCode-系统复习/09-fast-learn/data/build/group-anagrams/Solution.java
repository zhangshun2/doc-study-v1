import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        // 键是「字符排序后的字符串」，值是这一组的单词列表
        Map<String, List<String>> groups = new HashMap<>();

        for (String word : strs) {
            // 把单词的字符排序，异位词排序后必然相同
            char[] letters = word.toCharArray();
            Arrays.sort(letters);
            String key = new String(letters);

            // 这一组还没出现过，先建一个空列表放进去
            if (!groups.containsKey(key)) {
                groups.put(key, new ArrayList<String>());
            }
            groups.get(key).add(word);
        }

        // 哈希表里所有值就是答案，顺序随意
        return new ArrayList<List<String>>(groups.values());
    }
}