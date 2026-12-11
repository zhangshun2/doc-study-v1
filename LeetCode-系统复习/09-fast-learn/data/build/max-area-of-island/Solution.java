class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        if (grid == null || grid.length == 0) {
            return 0;
        }
        int rowCount = grid.length;
        int colCount = grid[0].length;
        int maxArea = 0;
        for (int row = 0; row < rowCount; row++) {
            for (int col = 0; col < colCount; col++) {
                if (grid[row][col] == 1) {
                    int currentArea = dfs(grid, row, col, rowCount, colCount);
                    if (currentArea > maxArea) {
                        maxArea = currentArea;
                    }
                }
            }
        }
        return maxArea;
    }

    private int dfs(int[][] grid, int row, int col, int rowCount, int colCount) {
        // 越界说明走出了地图，这条路没有面积
        if (row < 0 || row >= rowCount || col < 0 || col >= colCount) {
            return 0;
        }
        // 遇到水说明这座岛在这里断开
        if (grid[row][col] == 0) {
            return 0;
        }
        // 访问后立刻改成 0，相当于把它淹掉，防止四处乱走时重复计数
        grid[row][col] = 0;
        // 当前这一格先算 1 平方米
        int area = 1;
        // 四个方向各淹一次，返回的面积累加起来
        area += dfs(grid, row - 1, col, rowCount, colCount);
        area += dfs(grid, row + 1, col, rowCount, colCount);
        area += dfs(grid, row, col - 1, rowCount, colCount);
        area += dfs(grid, row, col + 1, rowCount, colCount);
        return area;
    }
}