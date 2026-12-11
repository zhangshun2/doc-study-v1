class Solution {
    public String longestPalindrome(String s) {
        int length = s.length();

        // 答案用「起点 + 长度」两个变量记下来，避免每找到一次就截一次字符串
        // 单字符本身就是回文，题目保证 s 非空，所以答案长度至少是 1
        int bestStart = 0;
        int bestLength = 1;

        // 每个下标都当一次中心：先按奇数长度扩，再按偶数长度扩
        for (int center = 0; center < length; center++) {

            // 情况一：奇数长度回文，center 就是正中间那个字符，如 "aba" 的 'b'
            int left = center;
            int right = center;

            // 两端字符相等就各外扩一格，扩到越界或字符不等为止
            while (left >= 0 && right < length && s.charAt(left) == s.charAt(right)) {
                left--;
                right++;
            }

            // 退出时 left 和 right 已经各多走了一步，真实回文区间是 [left+1, right-1]
            int currentLength = right - left - 1;

            // 只有严格更长才更新，等长时保留前面找到的那条
            if (currentLength > bestLength) {
                bestLength = currentLength;
                bestStart = left + 1;
            }

            // 情况二：偶数长度回文，中心是 center 与 center+1 之间的缝隙，如 "abba" 中间
            // 这里必须重新赋值，因为上面的 while 已经把 left、right 改掉了
            left = center;
            right = center + 1;

            // 和上面完全相同的扩张逻辑，只是起点错开一格
            while (left >= 0 && right < length && s.charAt(left) == s.charAt(right)) {
                left--;
                right++;
            }

            currentLength = right - left - 1;

            if (currentLength > bestLength) {
                bestLength = currentLength;
                bestStart = left + 1;
            }
        }

        // 用起点和长度截出答案：第二个参数是结束下标，不是长度
        return s.substring(bestStart, bestStart + bestLength);
    }
}