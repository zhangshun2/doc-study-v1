import java.util.Arrays;

class Solution {
    public int coinChange(int[] coins, int amount) {
        // 哨兵取 amount+1：真实答案最多是 amount 枚 1 元硬币，所以它一定比任何合法答案大
        int impossible = amount + 1;
        int[] dp = new int[amount + 1];

        // 一开始把所有金额都当成「凑不出」
        Arrays.fill(dp, impossible);

        // 凑出 0 元不需要任何硬币，这是整个递推的起点
        dp[0] = 0;

        // 金额从小到大推，保证用到 dp[money - coin] 时它已经算好
        for (int money = 1; money <= amount; money++) {
            // 枚举「最后一枚硬币」是谁，谁的方案硬币数最少就留谁
            for (int coin : coins) {
                // 硬币比目标金额还大，它不可能出现在方案里，跳过也顺便避免下标为负
                if (coin > money) {
                    continue;
                }
                int rest = money - coin;
                // 剩下的钱本身都凑不出，再加这一枚也凑不出
                if (dp[rest] == impossible) {
                    continue;
                }
                int candidate = dp[rest] + 1;
                if (candidate < dp[money]) {
                    dp[money] = candidate;
                }
            }
        }

        // 走完还是哨兵，说明这个金额根本凑不出来
        if (dp[amount] == impossible) {
            return -1;
        }
        return dp[amount];
    }
}