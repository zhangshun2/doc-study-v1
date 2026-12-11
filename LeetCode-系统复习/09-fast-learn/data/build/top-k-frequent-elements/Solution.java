import java.util.HashMap;
import java.util.Map;
import java.util.PriorityQueue;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        // 第一步：统计每个数字出现的次数
        Map<Integer, Integer> frequency = new HashMap<>();
        for (int num : nums) {
            Integer old = frequency.get(num);
            if (old == null) {
                frequency.put(num, 1);
            } else {
                frequency.put(num, old + 1);
            }
        }

        // 第二步：小顶堆，堆顶是当前候选里频次最低的那个
        // 比较器按频次升序排列，这样堆顶最容易被淘汰
        PriorityQueue<Map.Entry<Integer, Integer>> heap =
                new PriorityQueue<>((a, b) -> a.getValue() - b.getValue());

        for (Map.Entry<Integer, Integer> entry : frequency.entrySet()) {
            heap.offer(entry);
            // 超过 k 个就把频次最低的挤出去
            if (heap.size() > k) {
                heap.poll();
            }
        }

        // 第三步：把堆里剩下的 k 个取出来
        int[] result = new int[k];
        for (int i = 0; i < k; i++) {
            result[i] = heap.poll().getKey();
        }
        return result;
    }
}