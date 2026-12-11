import java.util.ArrayList;
import java.util.List;

class Solution {
    private static final double TARGET = 24.0;
    private static final double EPS = 1e-6;

    public boolean judgePoint24(int[] cards) {
        // 把 4 张整数牌统一转成 double，后面除法会产生小数
        List<Double> numbers = new ArrayList<>();
        for (int value : cards) {
            numbers.add((double) value);
        }
        return canMake(numbers);
    }

    // numbers 表示「还没算的那些数」，能凑出 24 返回 true
    private boolean canMake(List<Double> numbers) {
        // 只剩一个数：它就是整个表达式的结果，看它是不是 24
        if (numbers.size() == 1) {
            return Math.abs(numbers.get(0) - TARGET) < EPS;
        }

        int size = numbers.size();
        // 任取两个数先算一步，剩下的数继续参与后面的运算
        for (int first = 0; first < size; first++) {
            for (int second = first + 1; second < size; second++) {
                double leftNumber = numbers.get(first);
                double rightNumber = numbers.get(second);

                // 本轮没被选中的数，下一层原样保留
                List<Double> rest = new ArrayList<>();
                for (int index = 0; index < size; index++) {
                    if (index != first && index != second) {
                        rest.add(numbers.get(index));
                    }
                }

                // 这一对数能产生的全部不同结果：加、乘可交换只留一份，减、除两个方向都要
                List<Double> results = new ArrayList<>();
                results.add(leftNumber + rightNumber);
                results.add(leftNumber - rightNumber);
                results.add(rightNumber - leftNumber);
                results.add(leftNumber * rightNumber);
                if (rightNumber != 0) {
                    results.add(leftNumber / rightNumber);
                }
                if (leftNumber != 0) {
                    results.add(rightNumber / leftNumber);
                }

                for (double value : results) {
                    // 把这一步的结果并回剩余数字，规模从 size 变成 size - 1
                    List<Double> nextNumbers = new ArrayList<>(rest);
                    nextNumbers.add(value);
                    if (canMake(nextNumbers)) {
                        return true;
                    }
                }
            }
        }
        return false;
    }
}