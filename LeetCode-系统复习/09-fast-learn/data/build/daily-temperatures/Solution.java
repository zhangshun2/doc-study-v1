import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int dayCount = temperatures.length;
        int[] answer = new int[dayCount];
        // 栈里存"还没等到更高温"的日子下标，从栈底到栈顶温度单调不增
        Deque<Integer> waitingDays = new ArrayDeque<>();

        for (int today = 0; today < dayCount; today++) {
            int todayTemp = temperatures[today];
            // 今天比栈顶那些等待中的日子更热，它们的答案就是今天
            while (!waitingDays.isEmpty() && temperatures[waitingDays.peek()] < todayTemp) {
                int pastDay = waitingDays.pop();
                answer[pastDay] = today - pastDay;
            }
            // 今天自己也开始等待，压入栈顶
            waitingDays.push(today);
        }
        return answer;
    }
}