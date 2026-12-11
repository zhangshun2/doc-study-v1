class Solution {
    public int[] singleNumber(int[] nums) {
        // 第一步：全体异或，成对的数互相抵消，剩下 a ^ b
        int xorAll = 0;
        for (int num : nums) {
            xorAll ^= num;
        }

        // 第二步：取出 xorAll 里最低位的 1，说明 a 和 b 在这一位上不同
        // -xorAll 是补码取负，与运算后正好留下最低位的 1
        int lowestBit = xorAll & (-xorAll);

        // 第三步：按这一位把数组分成两组，各自异或
        int first = 0;
        int second = 0;
        for (int num : nums) {
            if ((num & lowestBit) == 0) {
                first ^= num;
            } else {
                second ^= num;
            }
        }

        return new int[]{first, second};
    }
}