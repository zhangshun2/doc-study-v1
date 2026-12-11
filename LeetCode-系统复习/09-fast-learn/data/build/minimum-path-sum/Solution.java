class Solution {
    public int minPathSum(int[][] grid) {
        int rowCount = grid.length;
        int colCount = grid[0].length;

        // 第一行只能从左边一路走过来，把代价依次累加（grid[0][0] 本身就是起点代价）
        for (int col = 1; col < colCount; col++) {
            grid[0][col] = grid[0][col] + grid[0][col - 1];
        }

        // 第一列只能从上边一路走下来，同理累加
        for (int row = 1; row < rowCount; row++) {
            grid[row][0] = grid[row][0] + grid[row - 1][0];
        }

        // 其余格子：来路只有「上方」和「左方」，挑便宜的那个加上自己的代价
        for (int row = 1; row < rowCount; row++) {
            for (int col = 1; col < colCount; col++) {
                int fromUp = grid[row - 1][col];
                int fromLeft = grid[row][col - 1];
                // 两格都已经算成「走到它的最小代价」，所以直接比大小
                if (fromUp < fromLeft) {
                    grid[row][col] = grid[row][col] + fromUp;
                } else {
                    grid[row][col] = grid[row][col] + fromLeft;
                }
            }
        }

        // 右下角此时存的就是「从左上角走到它的最小路径和」
        return grid[rowCount - 1][colCount - 1];
    }
}