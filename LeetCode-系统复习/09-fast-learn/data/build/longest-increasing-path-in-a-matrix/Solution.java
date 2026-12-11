class Solution {
    // 四个方向：下、上、右、左
    private static final int[][] DIRECTIONS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int longestIncreasingPath(int[][] matrix) {
        int rowCount = matrix.length;
        int colCount = matrix[0].length;
        // memo[r][c] 存「从 (r,c) 出发能走出的最长递增路径长度」，0 表示还没算过
        int[][] memo = new int[rowCount][colCount];
        int answer = 0;
        // 每个格子都当一次起点，取最大值
        for (int row = 0; row < rowCount; row++) {
            for (int col = 0; col < colCount; col++) {
                int lengthFromHere = dfs(matrix, memo, row, col);
                if (lengthFromHere > answer) {
                    answer = lengthFromHere;
                }
            }
        }
        return answer;
    }

    private int dfs(int[][] matrix, int[][] memo, int row, int col) {
        // 这一格以前算过，直接抄结果，不再往下搜
        if (memo[row][col] != 0) {
            return memo[row][col];
        }
        int bestLength = 1;   // 最差也能只站住自己这一格
        for (int[] direction : DIRECTIONS) {
            int nextRow = row + direction[0];
            int nextCol = col + direction[1];
            // 越界的邻居直接跳过
            if (nextRow < 0 || nextRow >= matrix.length) {
                continue;
            }
            if (nextCol < 0 || nextCol >= matrix[0].length) {
                continue;
            }
            // 只往严格更大的格子走：保证路径递增，也保证不会绕回自己
            if (matrix[nextRow][nextCol] <= matrix[row][col]) {
                continue;
            }
            int lengthThroughNext = 1 + dfs(matrix, memo, nextRow, nextCol);
            if (lengthThroughNext > bestLength) {
                bestLength = lengthThroughNext;
            }
        }
        // 算完立刻存档，后面别的格子问到同一格就能直接返回
        memo[row][col] = bestLength;
        return bestLength;
    }
}