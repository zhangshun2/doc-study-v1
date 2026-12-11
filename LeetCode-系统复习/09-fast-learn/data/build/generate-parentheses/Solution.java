import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> result = new ArrayList<String>();
        StringBuilder path = new StringBuilder();
        // 从「一个括号都没放」开始搜：n 对括号最终就是长度 2n 的串
        dfs(n, 0, 0, path, result);
        return result;
    }

    private void dfs(int n, int openCount, int closeCount, StringBuilder path, List<String> result) {
        // 长度已经到 2n，说明 n 个左括号、n 个右括号都就位且全程合法，收进答案
        if (path.length() == 2 * n) {
            result.add(path.toString());
            return;
        }

        // 左括号还没放满 n 个，这一位放 '(' 不会破坏任何约束
        if (openCount < n) {
            path.append('(');
            dfs(n, openCount + 1, closeCount, path, result);
            path.deleteCharAt(path.length() - 1);
        }

        // 右括号必须严格少于左括号，否则这个前缀永远补不成合法串，直接不搜
        if (closeCount < openCount) {
            path.append(')');
            dfs(n, openCount, closeCount + 1, path, result);
            path.deleteCharAt(path.length() - 1);
        }
    }
}