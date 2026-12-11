class Solution {
    public int change(int amount, int[] coins) {
        // ways[x] 表示凑出金额 x 的组合数（组合，不区分硬币先后顺序）
        int[] ways = new int[amount + 1];
        // 凑出 0 元的唯一方案是「一枚都不选」，这是全部递推的起点
        ways[0] = 1;

        // 外层固定硬币种类：一种硬币只在它自己这一轮被加入，组合不会被重复计数
        for (int coinIndex = 0; coinIndex < coins.length; coinIndex++) {
            int coin = coins[coinIndex];
            // 内层金额从小到大：读到的 ways[currentAmount - coin] 已用过本枚硬币，等于允许它重复使用
            for (int currentAmount = coin; currentAmount <= amount; currentAmount++) {
                int restAmount = currentAmount - coin;
                ways[currentAmount] = ways[currentAmount] + ways[restAmount];
            }
        }
        // 所有硬币都考虑完后，ways[amount] 就是答案
        return ways[amount];
    }
}