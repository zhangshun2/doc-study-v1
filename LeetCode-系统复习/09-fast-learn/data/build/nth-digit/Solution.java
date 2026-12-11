class Solution {
    public int findNthDigit(int n) {
        // 当前正在考察的是几位数：1 位数、2 位数、3 位数……
        long digitCount = 1;
        // 这一组里有多少个数字：1 位数有 9 个，2 位数有 90 个，3 位数有 900 个
        long numberCount = 9;
        // 这一组的第一个数字：1 位数从 1 开始，2 位数从 10 开始，3 位数从 100 开始
        long startNumber = 1;
        // 用 long 承接 n，后面要减去大量位数，int 会溢出
        long remaining = n;

        // 整组位数 = digitCount * numberCount，例如 2 位数这一组占 2*90 = 180 位
        // 整组都不够消耗，说明答案不在这一组：整组减掉，参数整体推进到下一组
        while (remaining > digitCount * numberCount) {
            remaining = remaining - digitCount * numberCount;
            digitCount = digitCount + 1;
            numberCount = numberCount * 10;
            startNumber = startNumber * 10;
        }

        // 此时 remaining 是「在当前这一组里的第几位」，从 1 开始数
        // 同组数字等长，所以 (remaining-1)/digitCount 直接就是组内偏移了几个数字
        long targetNumber = startNumber + (remaining - 1) / digitCount;

        // 再取余，得到答案是这个数字内部的下标，从 0 开始数
        int offsetInNumber = (int) ((remaining - 1) % digitCount);

        // 位数最多 9 位，转成字符串按下标取字符最直观
        String numberText = String.valueOf(targetNumber);
        char targetChar = numberText.charAt(offsetInNumber);

        // 字符减 '0' 才是数值 0~9，直接强转会拿到 ASCII 码
        return targetChar - '0';
    }
}