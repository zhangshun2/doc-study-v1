import java.util.HashMap;
import java.util.Map;

class Solution {
    private Map<Integer, Integer> inorderIndex = new HashMap<>();

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        // 先把中序里「值 -> 下标」全部存好，之后每次定位根节点都是 O(1)
        for (int index = 0; index < inorder.length; index++) {
            inorderIndex.put(inorder[index], index);
        }
        return build(preorder, 0, preorder.length - 1, 0, inorder.length - 1);
    }

    private TreeNode build(int[] preorder, int preLeft, int preRight, int inLeft, int inRight) {
        // 先序区间空了说明这个位置没有节点，返回 null 让父节点挂上去
        if (preLeft > preRight) {
            return null;
        }

        // 先序区间的第一个值一定是当前这棵子树的根
        int rootValue = preorder[preLeft];
        TreeNode root = new TreeNode(rootValue);

        // 回中序里找到根的位置，它左边有几个元素，左子树就有几个节点
        int rootInInorder = inorderIndex.get(rootValue);
        int leftSize = rootInInorder - inLeft;

        // 左子树：先序紧接在根后面取 leftSize 个，中序是根左边那一段
        root.left = build(preorder, preLeft + 1, preLeft + leftSize, inLeft, rootInInorder - 1);

        // 右子树：先序接在左子树的后面直到末尾，中序是根右边那一段
        root.right = build(preorder, preLeft + leftSize + 1, preRight, rootInInorder + 1, inRight);

        return root;
    }
}