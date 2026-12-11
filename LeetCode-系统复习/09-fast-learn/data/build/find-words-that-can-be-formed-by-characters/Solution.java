class Solution {
    public int countWords(String[] words, String chars) {
        // 第一步：统计 chars 里每个字母有多少个
        int[] available = new int[26];
        for (int i = 0; i < chars.length(); i++) {
            char c = chars.charAt(i);
            available[c - 'a']++;
        }

        int totalLength = 0;

        for (String word : words) {
            // 每个单词都要一份独立的库存副本，不能共用
            int[] remaining = new int[26];
            for (int i = 0; i < 26; i++) {
                remaining[i] = available[i];
            }

            boolean canForm = true;
            for (int i = 0; i < word.length(); i++) {
                char c = word.charAt(i);
                int index = c - 'a';

                // 这种字母已经用完了，当前单词拼不出来
                if (remaining[index] == 0) {
                    canForm = false;
                    break;
                }
                remaining[index]--;
            }

            if (canForm) {
                totalLength += word.length();
            }
        }

        return totalLength;
    }
}