class Solution {
    public String addStrings(String num1, String num2) {
        // 结果从低位往高位拼，拼完再整体反转
        StringBuilder result = new StringBuilder();

        // 两个指针分别指向两个字符串的末位，也就是最低位
        int index1 = num1.length() - 1;
        int index2 = num2.length() - 1;

        // carry 保存上一位传过来的进位，初始没有进位
        int carry = 0;

        // 只要还有数字没算完，或者还有进位没处理，就继续
        while (index1 >= 0 || index2 >= 0 || carry != 0) {
            // 这一位的和先放进上一次的进位
            int sum = carry;

            // num1 还有位就取出来加上，取完指针左移一格
            if (index1 >= 0) {
                int digit1 = num1.charAt(index1) - '0';
                sum = sum + digit1;
                index1 = index1 - 1;
            }

            // num2 还有位就取出来加上，取完指针左移一格
            if (index2 >= 0) {
                int digit2 = num2.charAt(index2) - '0';
                sum = sum + digit2;
                index2 = index2 - 1;
            }

            // 这一位只留个位数，十位数成为新的进位
            int currentDigit = sum % 10;
            carry = sum / 10;

            // 先把个位接到结果尾部，所以整体是低位在前
            result.append(currentDigit);
        }

        // 低位在前的结果反转一次，才得到正常的从高位到低位
        return result.reverse().toString();
    }
}