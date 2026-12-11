class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int length1 = text1.length();
        int length2 = text2.length();

        // dp[i][j]：text1 的前 i 个字符 与 text2 的前 j 个字符 的最长公共子序列长度
        // 多开一行一列，第 0 行/第 0 列表示「空串」，天然是 0，省掉所有边界判断
        int[][] dp = new int[length1 + 1][length2 + 1];

        // 按行从上到下、行内从左到右填表：每个格子只依赖上、左、左上三个已算好的格子
        for (int i = 1; i <= length1; i++) {
            for (int j = 1; j <= length2; j++) {
                // 下标 i、j 是「长度」，取字符要减一
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    // 这两个字符能直接接在公共子序列末尾，长度加一
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    // 字符对不上，说明至少有一个用不上：分别丢掉一边，取更好的结果
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }

        return dp[length1][length2];
    }
}