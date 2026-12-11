class Solution {
    public int canCompleteCircuit(int[] gas, int[] cost) {
        int stationCount = gas.length;

        // 全程总账：所有站加的油减去所有段路的耗油，为负就说明怎么走都跑不完一圈
        int totalDiff = 0;

        // 从当前起点出发、走到当前位置之后，油箱里还剩多少油
        int currentTank = 0;

        // 当前正在尝试的起点
        int startIndex = 0;

        for (int i = 0; i < stationCount; i++) {
            // 这一站的净收益：加的油减去开到下一站的耗油
            int stationDiff = gas[i] - cost[i];

            // 总账和当前起点的账，各记一笔
            totalDiff = totalDiff + stationDiff;
            currentTank = currentTank + stationDiff;

            // 油箱变负，说明从 startIndex 到 i 之间任何一站出发，都过不了 i 到 i+1 这一段
            // 于是整段作废：起点直接跳到 i + 1，油箱清零，重新开始记账
            if (currentTank < 0) {
                startIndex = i + 1;
                currentTank = 0;
            }
        }

        // 总油量不够，说明任何起点都无解
        if (totalDiff < 0) {
            return -1;
        }

        // 题目保证答案唯一，最后剩下的这个起点就是答案
        return startIndex;
    }
}