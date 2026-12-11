import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public String removeDuplicateLetters(String s) {
        // 先数一遍每个字母总共出现几次，用来判断"这个字母后面还会不会再出现"
        int[] remainCount = new int[26];
        for (int index = 0; index < s.length(); index++) {
            char current = s.charAt(index);
            remainCount[current - 'a']++;
        }

        // inStack[字母] 表示它是否已经在结果里，防止同一个字母被放两次
        boolean[] inStack = new boolean[26];
        Deque<Character> stack = new ArrayDeque<>();

        for (int index = 0; index < s.length(); index++) {
            char current = s.charAt(index);

            // 先把当前字符的剩余次数减掉，剩下的是"它后面还会出现的次数"
            remainCount[current - 'a']--;

            // 已经放过的字母直接跳过，否则结果会重复
            if (inStack[current - 'a']) {
                continue;
            }

            // 栈顶比当前字母大，说明把它换成当前字母能让字典序更小
            while (!stack.isEmpty()) {
                char top = stack.peek();

                // 栈顶不比当前字母大，换掉反而更大，停
                if (top <= current) {
                    break;
                }

                // 栈顶字母后面不会再出现了，弹掉就永远丢了，必须留下
                if (remainCount[top - 'a'] == 0) {
                    break;
                }

                // 两个条件都满足：弹掉栈顶，让更小的当前字母顶到前面
                stack.pop();
                inStack[top - 'a'] = false;
            }

            // 当前字母入栈，并标记为已使用
            stack.push(current);
            inStack[current - 'a'] = true;
        }

        // 栈顶是最后面的字符，从栈底往栈顶读才是答案的正序
        StringBuilder result = new StringBuilder();
        while (!stack.isEmpty()) {
            result.append(stack.pollLast());
        }
        return result.toString();
    }
}