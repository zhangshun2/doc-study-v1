import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // ========== 读入形态 ==========
        // 只有一行：n 个整数（像素值），中间用空格分开；1<=n<=100，每个值在 [0,255]
        // 关键：题面「没有」先告诉你 n！个数只能数出来，
        // 所以不能写 for(i=0;i<n;i++)，要一路读到输入结束（EOF）为止。
        Scanner sc = new Scanner(System.in);
        List<Integer> list = new ArrayList<>();
        while (sc.hasNextInt()) {          // 顺带兼容：连续多个空格、Tab、甚至被折成好几行
            list.add(sc.nextInt());
        }
        int[] img = new int[list.size()];
        for (int i = 0; i < img.length; i++) {
            img[i] = list.get(i);
        }

        // ========== 输出格式 ==========
        // 一个整数 k：使新图平均值最接近 128；多个 k 并列时输出最小的那个
        System.out.println(getResult(img));
    }

    static int getResult(int[] img) {
        int len = img.length;
        int target = 128 * len;            // 把「平均值差」两边同乘 len 变成「总和差」，全程整数
        int bestDiff = Integer.MAX_VALUE;
        int ans = 0;

        // k 只需试 -127 ~ 128（推导见第二节），从小到大枚举
        for (int k = -127; k <= 128; k++) {
            int sum = 0;
            for (int v : img) {
                int nv = v + k;
                if (nv < 0) {
                    nv = 0;                // 截断：新像素值 <0 归 0
                } else if (nv > 255) {
                    nv = 255;              // 截断：新像素值 >255 归 255
                }
                sum += nv;
            }
            int diff = Math.abs(sum - target);
            if (diff < bestDiff) {         // 严格小于：并列时不更新，先试到的（更小的）k 自然留下
                bestDiff = diff;
                ans = k;
            }
        }
        return ans;
    }
}
