import java.util.ArrayDeque;
import java.util.Queue;

class Solution {
    public int orangesRotting(int[][] grid) {
        int rows = grid.length;
        int cols = grid[0].length;
        int[] rowStep = {1, -1, 0, 0};
        int[] colStep = {0, 0, 1, -1};

        Queue<int[]> queue = new ArrayDeque<>();
        int freshCount = 0;

        // 第一遍扫描：腐烂橘子全部入队当作 BFS 的多源起点，同时数出新鲜橘子总数
        for (int row = 0; row < rows; row++) {
            for (int col = 0; col < cols; col++) {
                if (grid[row][col] == 2) {
                    queue.offer(new int[]{row, col});
                } else if (grid[row][col] == 1) {
                    freshCount++;
                }
            }
        }

        // 一开始就没有新鲜橘子，0 分钟就已经全部腐烂
        if (freshCount == 0) {
            return 0;
        }

        int minutes = 0;

        // 一层 BFS 就是一分钟：先把当前这一层全部出队，才轮到下一分钟
        while (!queue.isEmpty() && freshCount > 0) {
            minutes++;
            int layerSize = queue.size();
            for (int i = 0; i < layerSize; i++) {
                int[] current = queue.poll();
                int row = current[0];
                int col = current[1];
                for (int d = 0; d < 4; d++) {
                    int nextRow = row + rowStep[d];
                    int nextCol = col + colStep[d];
                    // 越界就直接跳过
                    if (nextRow < 0 || nextRow >= rows || nextCol < 0 || nextCol >= cols) {
                        continue;
                    }
                    // 只有新鲜橘子才会被感染，0 和 2 都不用管
                    if (grid[nextRow][nextCol] != 1) {
                        continue;
                    }
                    // 就地改成 2，等于「已访问」标记，保证每个橘子只入队一次
                    grid[nextRow][nextCol] = 2;
                    freshCount--;
                    queue.offer(new int[]{nextRow, nextCol});
                }
            }
        }

        // 队列跑空了还有新鲜橘子，说明它被空格隔绝，永远烂不掉
        if (freshCount > 0) {
            return -1;
        }
        return minutes;
    }
}