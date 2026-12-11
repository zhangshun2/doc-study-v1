import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public String decodeString(String s) {
        // 次数栈：保存「进入这一层括号前，那个还没结算的重复次数」
        Deque<Integer> repeatStack = new ArrayDeque<>();
        // 前缀栈：保存「进入这一层括号前，外层已经拼好的字符串」
        Deque<StringBuilder> prefixStack = new ArrayDeque<>();

        // 当前这一层正在拼的字符串
        StringBuilder currentText = new StringBuilder();
        // 当前正在读的重复次数（可能有多位，所以边读边累加）
        int currentNumber = 0;

        for (int index = 0; index < s.length(); index++) {
            char ch = s.charAt(index);

            if (ch >= '0' && ch <= '9') {
                // 数字可能不止一位，读下一位时要先把已有数字乘 10 再相加
                currentNumber = currentNumber * 10 + (ch - '0');
            } else if (ch == '[') {
                // 进入新的一层：外层的前缀和次数先存起来，本层从空串、0 次重新开始
                repeatStack.push(currentNumber);
                prefixStack.push(currentText);
                currentNumber = 0;
                currentText = new StringBuilder();
            } else if (ch == ']') {
                // 这一层结束：先取出它要重复的次数，再取出外层前缀
                int repeatCount = repeatStack.pop();
                StringBuilder outerText = prefixStack.pop();
                // 把本层的结果重复 repeatCount 次，整块接回外层前缀之后
                for (int times = 0; times < repeatCount; times++) {
                    outerText.append(currentText);
                }
                // 现在外层接着往下拼，当前层的内容已经并入 outerText
                currentText = outerText;
                currentNumber = 0;
            } else {
                // 普通字母：直接接到当前这一层末尾
                currentText.append(ch);
            }
        }

        // 扫完后 currentText 就是最终结果（所有层都已经弹栈合并回来了）
        return currentText.toString();
    }
}