import java.util.*;

class Solution {
    public List<Integer> countSmaller(int[] nums) {
        int n = nums.length;
        int offset = 10001;      // 把值域 [-10000, 10000] 平移到下标 [1, 20001]
        int[] tree = new int[20002];
        int[] counts = new int[n];

        // 从右往左扫：树状数组里始终只有「当前元素的右侧」那些数
        for (int i = n - 1; i >= 0; i--) {
            int rank = nums[i] + offset;
            // 查比当前值小的个数，就是前缀和 [1, rank-1]
            counts[i] = query(tree, rank - 1);
            // 把当前值登记进树状数组，供更左边的元素来查
            update(tree, rank, 1);
        }

        List<Integer> result = new ArrayList<Integer>();
        for (int i = 0; i < n; i++) {
            result.add(counts[i]);
        }
        return result;
    }

    private int query(int[] tree, int index) {
        int sum = 0;
        while (index > 0) {
            sum += tree[index];
            int lowBit = index & (-index);
            index -= lowBit;
        }
        return sum;
    }

    private void update(int[] tree, int index, int delta) {
        int lastIndex = tree.length - 1;
        while (index <= lastIndex) {
            tree[index] += delta;
            int lowBit = index & (-index);
            index += lowBit;
        }
    }
}