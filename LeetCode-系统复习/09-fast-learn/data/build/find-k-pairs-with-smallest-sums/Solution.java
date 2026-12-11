import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

class Solution {
    public List<List<Integer>> kSmallestPairs(int[] nums1, int[] nums2, int k) {
        List<List<Integer>> result = new ArrayList<>();

        // 堆里存“下标对”，比较时才去数组里取和，避免把和值再反查位置
        PriorityQueue<int[]> minHeap = new PriorityQueue<>(
                (pairA, pairB) -> Integer.compare(
                        nums1[pairA[0]] + nums2[pairA[1]],
                        nums1[pairB[0]] + nums2[pairB[1]]));

        // 把每一行看成一条递增链：固定 nums1[row] 时，和随列号单调变大，
        // 所以每行只把最小的第 0 列作为代表先放进去
        int rowCount = Math.min(nums1.length, k);
        for (int row = 0; row < rowCount; row++) {
            minHeap.offer(new int[]{row, 0});
        }

        // 每弹出一个全局最小，就把同行下一列补进来，保证这行不会被漏掉
        while (k > 0 && !minHeap.isEmpty()) {
            int[] currentPair = minHeap.poll();
            int rowIndex = currentPair[0];
            int columnIndex = currentPair[1];

            List<Integer> pairValues = new ArrayList<>();
            pairValues.add(nums1[rowIndex]);
            pairValues.add(nums2[columnIndex]);
            result.add(pairValues);

            // 同一行的下一列还存在，才继续入堆（判断越界必须放在前面）
            int nextColumn = columnIndex + 1;
            if (nextColumn < nums2.length) {
                minHeap.offer(new int[]{rowIndex, nextColumn});
            }

            k = k - 1;
        }

        return result;
    }
}