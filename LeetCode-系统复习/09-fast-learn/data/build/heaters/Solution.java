import java.util.Arrays;

class Solution {
    public int findRadius(int[] houses, int[] heaters) {
        // 两组坐标都排序，后面才能依赖“房屋右移时最近供暖器不回退”
        Arrays.sort(houses);
        Arrays.sort(heaters);

        int heaterIndex = 0;
        int radius = 0;

        // 从左到右处理每间房屋，统一半径由最难覆盖的那间房屋决定
        for (int house : houses) {
            // 下一个供暖器只要不比当前远就右移，直到指针停在最近处
            while (heaterIndex + 1 < heaters.length) {
                int currentDistance = Math.abs(heaters[heaterIndex] - house);
                int nextDistance = Math.abs(heaters[heaterIndex + 1] - house);
                if (nextDistance > currentDistance) {
                    break;
                }
                heaterIndex++;
            }

            // 此时当前指针就是离这间房屋最近的供暖器
            int nearestDistance = Math.abs(heaters[heaterIndex] - house);

            // 所有房屋都要覆盖，所以答案取所有最近距离中的最大值
            if (nearestDistance > radius) {
                radius = nearestDistance;
            }
        }

        return radius;
    }
}