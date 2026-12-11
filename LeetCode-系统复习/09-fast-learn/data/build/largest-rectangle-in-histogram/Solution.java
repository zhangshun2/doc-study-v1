import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length;
        // 栈里只放"还没确定右边界"的柱子下标，对应高度从栈底到栈顶严格递增
        Deque<Integer> stack = new ArrayDeque<>();
        int maxArea = 0;

        // right 走到 n 时用一个高度 0 的哨兵，逼着栈里剩下的柱子全部结算
        for (int right = 0; right <= n; right++) {
            int currentHeight;
            if (right == n) {
                currentHeight = 0;
            } else {
                currentHeight = heights[right];
            }

            // 当前柱子比栈顶矮：栈顶柱子的右边界就是 right，可以立刻结算它的最大矩形
            while (!stack.isEmpty() && heights[stack.peek()] > currentHeight) {
                // 先记住被弹出的下标，再取高度；弹出后新的栈顶才是它的左边界
                int heightIndex = stack.pop();
                int height = heights[heightIndex];

                int leftBoundary;
                if (stack.isEmpty()) {
                    leftBoundary = -1;
                } else {
                    leftBoundary = stack.peek();
                }

                // 左右两根边界柱子都比它矮，不能算进宽度，所以宽度是 right - left - 1
                int width = right - leftBoundary - 1;
                int area = height * width;
                if (area > maxArea) {
                    maxArea = area;
                }
            }

            // 还没找到右边界的柱子先入栈等着；哨兵位置只是来触发结算的，不再入栈
            if (right < n) {
                stack.push(right);
            }
        }

        return maxArea;
    }
}