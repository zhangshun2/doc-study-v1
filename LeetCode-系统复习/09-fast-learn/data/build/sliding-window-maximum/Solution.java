import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] result = new int[n - k + 1];

        // 队列里存“下标”，从队头到队尾下标递增、对应的值严格递减，队头永远是窗口最大值
        Deque<Integer> maxIndexDeque = new ArrayDeque<Integer>();

        for (int right = 0; right < n; right++) {
            // 第一步：窗口左边界是 right - k + 1，队头下标如果已经跑到左边界左边，就永久丢掉
            int left = right - k + 1;
            while (!maxIndexDeque.isEmpty() && maxIndexDeque.peekFirst() < left) {
                maxIndexDeque.pollFirst();
            }

            // 第二步：新元素要从队尾挤进来，队尾那些比它小的旧元素永远当不了最大值，直接弹掉
            while (!maxIndexDeque.isEmpty() && nums[maxIndexDeque.peekLast()] <= nums[right]) {
                maxIndexDeque.pollLast();
            }

            // 第三步：新下标入队，此时队列的单调性恢复
            maxIndexDeque.offerLast(right);

            // 第四步：窗口凑满 k 个数之后，每走一步就记录一次队头对应的值
            if (right >= k - 1) {
                result[left] = nums[maxIndexDeque.peekFirst()];
            }
        }

        return result;
    }
}