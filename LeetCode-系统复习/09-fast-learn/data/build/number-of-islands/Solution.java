import java.util.ArrayDeque;
import java.util.Queue;

class Solution {
    public int numIslands(char[][] grid) {
        // 行列数先存下来：后面判越界、入队要反复用，避免到处写 grid[0].length
        int rowCount = grid.length;
        int colCount = grid[0].length;

        int islandCount = 0;

        // 逐格扫描整张图：岛屿可能出现在任何位置，所以每一格都必须亲眼看一次
        for (int row = 0; row < rowCount; row++) {
            for (int col = 0; col < colCount; col++) {
                // 是水就跳过；是陆地才可能是一座还没数过的岛
                if (grid[row][col] != '1') {
                    continue;
                }

                // 走到这里说明这格陆地没被之前的岛认领过，新岛数量加一
                islandCount++;

                // 立刻改成水：既是"已访问"的记号，也是防止重复计数的关键
                grid[row][col] = '0';

                // 用队列做宽度优先搜索，把和它连通的陆地一格一格淹掉
                Queue<int[]> queue = new ArrayDeque<int[]>();
                queue.offer(new int[]{row, col});

                // 队列不空，说明这座岛还有陆地没处理完
                while (!queue.isEmpty()) {
                    // 取出一格陆地，准备检查它的上下左右
                    int[] current = queue.poll();
                    int currentRow = current[0];
                    int currentCol = current[1];

                    // 上方邻居：先判越界，再取数组，顺序不能反
                    if (currentRow - 1 >= 0 && grid[currentRow - 1][currentCol] == '1') {
                        // 先淹再入队，保证同一个格子最多进队一次
                        grid[currentRow - 1][currentCol] = '0';
                        queue.offer(new int[]{currentRow - 1, currentCol});
                    }

                    // 下方邻居
                    if (currentRow + 1 < rowCount && grid[currentRow + 1][currentCol] == '1') {
                        grid[currentRow + 1][currentCol] = '0';
                        queue.offer(new int[]{currentRow + 1, currentCol});
                    }

                    // 左方邻居
                    if (currentCol - 1 >= 0 && grid[currentRow][currentCol - 1] == '1') {
                        grid[currentRow][currentCol - 1] = '0';
                        queue.offer(new int[]{currentRow, currentCol - 1});
                    }

                    // 右方邻居
                    if (currentCol + 1 < colCount && grid[currentRow][currentCol + 1] == '1') {
                        grid[currentRow][currentCol + 1] = '0';
                        queue.offer(new int[]{currentRow, currentCol + 1});
                    }
                }
                // 队列空了：这座岛所有连通陆地都变成了水，回到外层继续找下一座
            }
        }

        return islandCount;
    }
}