import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> result = new ArrayList<>();
        int rowCount = matrix.length;
        int colCount = matrix[0].length;

        // 四条边界框住"还没走过"的区域，初始就是整个矩阵
        int top = 0;
        int bottom = rowCount - 1;
        int left = 0;
        int right = colCount - 1;

        // 只要上下、左右还没交叉，就说明还有一圈可以剥
        while (top <= bottom && left <= right) {
            // 第 1 条边：沿上边界从左到右，整行走完
            for (int col = left; col <= right; col++) {
                result.add(matrix[top][col]);
            }
            // 这一行已经进结果了，永久移出未访问区域
            top++;

            // 第 2 条边：沿右边界从上到下，整列走完
            for (int row = top; row <= bottom; row++) {
                result.add(matrix[row][right]);
            }
            // 这一列也收掉
            right--;

            // 上边界可能已经越过下边界（矩阵只剩一行），此时下边界不能再走
            if (top <= bottom) {
                // 第 3 条边：沿下边界从右到左
                for (int col = right; col >= left; col--) {
                    result.add(matrix[bottom][col]);
                }
                bottom--;
            }

            // 左边界可能已经越过右边界（矩阵只剩一列），此时左边界不能再走
            if (left <= right) {
                // 第 4 条边：沿左边界从下到上
                for (int row = bottom; row >= top; row--) {
                    result.add(matrix[row][left]);
                }
                left++;
            }
        }
        return result;
    }
}