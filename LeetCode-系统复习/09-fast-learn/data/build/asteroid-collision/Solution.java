import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        // 栈里存放"还活着、且尚未被右边行星撞到"的小行星,栈底在最左边
        Deque<Integer> stack = new ArrayDeque<>();

        for (int asteroid : asteroids) {
            // alive 表示当前这颗行星是否还在场上
            boolean alive = true;

            // 只有「新来的是往左飞(-)」且「栈顶是往右飞(+)」才会相撞;
            // 撞赢一次后可能还要继续撞新的栈顶,所以用 while
            while (alive && asteroid < 0 && !stack.isEmpty() && stack.peek() > 0) {
                int topAsteroid = stack.peek();

                if (topAsteroid < -asteroid) {
                    // 栈顶更小,被撞碎出局,当前行星留下继续和下一个栈顶比
                    stack.pop();
                } else if (topAsteroid == -asteroid) {
                    // 一样大,同归于尽:栈顶出局,当前行星也出局
                    stack.pop();
                    alive = false;
                } else {
                    // 栈顶更大,当前行星被撞碎
                    alive = false;
                }
            }

            // 打完还活着(或根本没打起来)才入栈
            if (alive) {
                stack.push(asteroid);
            }
        }

        // push 从头部进,pop 出来是逆序,所以从数组末尾往前填
        int[] result = new int[stack.size()];
        for (int index = result.length - 1; index >= 0; index--) {
            result[index] = stack.pop();
        }
        return result;
    }
}