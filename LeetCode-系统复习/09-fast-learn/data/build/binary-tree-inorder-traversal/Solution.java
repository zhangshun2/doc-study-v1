import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> result = new ArrayList<Integer>();
        Deque<TreeNode> stack = new ArrayDeque<TreeNode>();
        TreeNode current = root;

        // 只要还有没走过的节点，或者栈里还有「左孩子走完、等着输出」的祖先，就继续
        while (current != null || !stack.isEmpty()) {
            // 一路向左压栈：把中序里排在当前节点前面的祖先都记下来
            while (current != null) {
                stack.push(current);
                current = current.left;
            }

            // 左边走到底了，栈顶就是当前最左的节点，它的左子树已经完成，可以输出
            current = stack.pop();
            result.add(current.val);

            // 根输出完了，下一轮去处理它的右子树
            current = current.right;
        }

        return result;
    }
}