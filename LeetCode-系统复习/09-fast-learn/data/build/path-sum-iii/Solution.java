import java.util.HashMap;
import java.util.Map;

class Solution {
    private Map<Long, Integer> prefixCount = new HashMap<>();
    private int targetSum;
    private int pathCount = 0;

    public int pathSum(TreeNode root, int targetSum) {
        this.targetSum = targetSum;
        this.pathCount = 0;

        // 空前缀和出现 1 次：让「从根节点开始的路径」也能被算进去
        prefixCount.put(0L, 1);

        dfs(root, 0L);
        return pathCount;
    }

    /**
     * @param node          当前节点
     * @param currentPrefix 从根到当前节点的路径和
     */
    private void dfs(TreeNode node, long currentPrefix) {
        if (node == null) {
            return;
        }

        // 走到当前节点，前缀和更新
        currentPrefix = currentPrefix + node.val;

        // 若存在某个祖先，使得「当前前缀 - 它的前缀 = target」，就找到了若干条路径
        long needed = currentPrefix - targetSum;
        Integer matched = prefixCount.get(needed);
        if (matched != null) {
            pathCount += matched;
        }

        // 把当前前缀记入表，供子树使用
        Integer old = prefixCount.get(currentPrefix);
        if (old == null) {
            prefixCount.put(currentPrefix, 1);
        } else {
            prefixCount.put(currentPrefix, old + 1);
        }

        // 继续往下走
        dfs(node.left, currentPrefix);
        dfs(node.right, currentPrefix);

        // 回退：离开这个节点时，它的前缀和不能再影响别的分支
        int remain = prefixCount.get(currentPrefix) - 1;
        if (remain == 0) {
            prefixCount.remove(currentPrefix);
        } else {
            prefixCount.put(currentPrefix, remain);
        }
    }
}