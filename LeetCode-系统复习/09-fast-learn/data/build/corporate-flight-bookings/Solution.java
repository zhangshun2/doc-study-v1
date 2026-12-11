class Solution {
    public int[] corpFlightBookings(int[][] bookings, int n) {
        // 差分数组：diff[i] 记录「第 i 号航班比第 i-1 号航班多订了几位」
        int[] diff = new int[n + 2];
        for (int[] booking : bookings) {
            int first = booking[0];
            int last = booking[1];
            int seats = booking[2];
            // 区间左端加上座位数：从这里开始，后面每一格都多 seats
            diff[first] = diff[first] + seats;
            // 右端点的下一格减去座位数：把这份影响在区间之后收回去
            diff[last + 1] = diff[last + 1] - seats;
        }
        int[] answer = new int[n];
        int runningSum = 0;
        // 从头累加差分，runningSum 就是当前航班的真实座位总数
        for (int flight = 1; flight <= n; flight++) {
            runningSum = runningSum + diff[flight];
            answer[flight - 1] = runningSum;
        }
        return answer;
    }
}