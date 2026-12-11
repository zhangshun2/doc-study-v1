import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        // 建图：graph.get(先修课) 里存所有「靠它解锁」的后续课
        List<List<Integer>> graph = new ArrayList<>();
        for (int course = 0; course < numCourses; course++) {
            graph.add(new ArrayList<Integer>());
        }

        // inDegree[course] = 这门课还有几门先修课没修完
        int[] inDegree = new int[numCourses];
        for (int index = 0; index < prerequisites.length; index++) {
            int laterCourse = prerequisites[index][0];   // 想学的那门课
            int firstCourse = prerequisites[index][1];   // 必须先修完的那门课
            graph.get(firstCourse).add(laterCourse);      // 边方向：先修 -> 后学
            inDegree[laterCourse]++;                      // 后学的课多欠一门
        }

        // 入度为 0 的课没有先修要求，先全部入队作为起点
        Deque<Integer> queue = new ArrayDeque<>();
        for (int course = 0; course < numCourses; course++) {
            if (inDegree[course] == 0) {
                queue.offerLast(course);
            }
        }

        // finishedCount 记录真正修完的课数
        int finishedCount = 0;
        while (!queue.isEmpty()) {
            int currentCourse = queue.pollFirst();
            finishedCount++;                              // 出队即代表这门课修完

            // 修完当前课，所有后继课的先修欠账减一；欠账清零就能入队
            List<Integer> nextCourses = graph.get(currentCourse);
            for (int index = 0; index < nextCourses.size(); index++) {
                int nextCourse = nextCourses.get(index);
                inDegree[nextCourse]--;
                if (inDegree[nextCourse] == 0) {
                    queue.offerLast(nextCourse);
                }
            }
        }

        // 修完的课数等于总课数说明没有环，否则剩下的课互相卡死
        return finishedCount == numCourses;
    }
}