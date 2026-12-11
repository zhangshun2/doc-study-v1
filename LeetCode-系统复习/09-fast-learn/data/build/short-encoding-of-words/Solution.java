import java.util.HashSet;
import java.util.Set;

class Solution {
    public int minimumLengthEncoding(String[] words) {
        // 第一步：把所有单词装进集合。用集合是因为它顺手帮我们去重，["a","a"] 只算一次
        Set<String> keepSet = new HashSet<>();
        for (String word : words) {
            keepSet.add(word);
        }

        // 第二步：对每个单词，把它的所有「真后缀」从集合里删掉
        // 真后缀 = 砍掉开头 1 个字符、2 个字符……一直砍到只剩最后 1 个字符
        // 为什么能删：后缀可以蹭在带它的那个长单词里，不用单独占位置
        for (String word : words) {
            for (int start = 1; start < word.length(); start++) {
                String suffix = word.substring(start);
                // 集合里没有这个后缀时，remove 会安静地返回 false，不用特判
                keepSet.remove(suffix);
            }
        }

        // 第三步：集合里剩下的都是「不是任何单词后缀」的词，每个都得单独写一遍
        // 每个单词后面还要跟一个 '#' 做分隔，所以是 长度 + 1
        int totalLength = 0;
        for (String word : keepSet) {
            totalLength = totalLength + word.length() + 1;
        }
        return totalLength;
    }
}