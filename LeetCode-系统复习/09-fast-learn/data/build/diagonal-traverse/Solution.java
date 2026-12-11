class Solution {
    public int[] findDiagonalOrder(int[][] mat) {
        int rowCount = mat.length;
        int colCount = mat[0].length;
        int[] result = new int[rowCount * colCount];
        int resultIndex = 0;

        // 对角线编号 diagonal = row + col，同一条线上的格子编号相同，共 rowCount + colCount - 1 条
        for (int diagonal = 0; diagonal <= rowCount + colCount - 2; diagonal++) {
            if (diagonal % 2 == 0) {
                // 偶数条：方向是左下 -> 右上，起点行尽量大，所以夹到 rowCount - 1
                int startRow = Math.min(diagonal, rowCount - 1);
                int startCol = diagonal - startRow;
                int row = startRow;
                int col = startCol;
                // 行减列加，直到走出上边或右边
                while (row >= 0 && col < colCount) {
                    result[resultIndex] = mat[row][col];
                    resultIndex++;
                    row--;
                    col++;
                }
            } else {
                // 奇数条：方向是右上 -> 左下，起点列尽量大，所以夹到 colCount - 1
                int startCol = Math.min(diagonal, colCount - 1);
                int startRow = diagonal - startCol;
                int row = startRow;
                int col = startCol;
                // 行加列减，直到走出下边或左边
                while (row < rowCount && col >= 0) {
                    result[resultIndex] = mat[row][col];
                    resultIndex++;
                    row++;
                    col--;
                }
            }
        }
        return result;
    }
}