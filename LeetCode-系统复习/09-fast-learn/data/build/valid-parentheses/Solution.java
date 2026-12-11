import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();

        for (int index = 0; index < s.length(); index++) {
            char current = s.charAt(index);

            if (current == '(' || current == '[' || current == '{') {
                // 左括号还不知道能不能配上，先压栈等它的另一半
                stack.push(current);
            } else {
                // 右括号必须和栈顶配对，栈空说明它前面没有左括号，直接不合法
                if (stack.isEmpty()) {
                    return false;
                }

                char expectedOpen = matchingOpen(current);
                char actualOpen = stack.pop();

                // 类型不一致，说明闭合顺序或类型错了
                if (actualOpen != expectedOpen) {
                    return false;
                }
            }
        }

        // 栈里还有残留左括号，说明它们没被闭合
        return stack.isEmpty();
    }

    // 把右括号翻译成它期望的左括号，用 if 分支写清楚，避免三元套娃
    private char matchingOpen(char closeBracket) {
        if (closeBracket == ')') {
            return '(';
        }
        if (closeBracket == ']') {
            return '[';
        }
        return '{';
    }
}