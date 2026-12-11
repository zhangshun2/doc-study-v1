import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public int calculate(String s) {
        Deque<Integer> stack = new ArrayDeque<Integer>();
        int number = 0;
        char lastOperator = '+';

        for (int i = 0; i < s.length(); i++) {
            char current = s.charAt(i);

            // 是数字就把它累积成完整整数，例如先读 '1' 再读 '2' 得到 12
            if (current >= '0' && current <= '9') {
                number = number * 10 + (current - '0');
            }

            // 一个数读完了吗：遇到运算符，或者已经走到字符串末尾
            boolean isOperator = (current == '+') || (current == '-') || (current == '*') || (current == '/');
            boolean isEnd = (i == s.length() - 1);

            // 只有这两种情况才结算上一个数；空格两边都不满足，直接跳过
            if (isOperator || isEnd) {
                if (lastOperator == '+') {
                    // 加减优先级低，先把这一项挂到栈上，留给最后统一求和
                    stack.push(number);
                } else if (lastOperator == '-') {
                    // 减号直接压成负数，收尾时就只剩「全部相加」一种逻辑
                    stack.push(-number);
                } else if (lastOperator == '*') {
                    // 乘除优先级高，立刻和栈顶结合，栈里永远只留待相加的项
                    stack.push(stack.pop() * number);
                } else {
                    // 整数除法向零截断，正好符合题目要求
                    stack.push(stack.pop() / number);
                }

                // 记下当前运算符给下一个数用；末尾是数字时不能覆盖 lastOperator
                if (isOperator) {
                    lastOperator = current;
                }
                number = 0;
            }
        }

        // 栈里全是待相加的项，逐个累加就是答案
        int result = 0;
        for (int value : stack) {
            result += value;
        }
        return result;
    }
}