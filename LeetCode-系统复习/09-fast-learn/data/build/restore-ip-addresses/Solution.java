import java.util.ArrayList;
import java.util.List;

class Solution {
    private List<String> result = new ArrayList<String>();

    public List<String> restoreIpAddresses(String s) {
        // 4 段每段 1~3 位，总长度只能落在 4~12 之间
        if (s.length() < 4 || s.length() > 12) {
            return result;
        }
        StringBuilder path = new StringBuilder();
        backtrack(s, 0, 0, path);
        return result;
    }

    // start：本段从哪个字符开始；segmentCount：已经切好了几段
    private void backtrack(String s, int start, int segmentCount, StringBuilder path) {
        // 已经切满 4 段：必须一点不剩地用完整串，才算一个合法地址
        if (segmentCount == 4) {
            if (start == s.length()) {
                // path 末尾多拼了一个点，收答案前去掉
                result.add(path.substring(0, path.length() - 1));
            }
            return;
        }

        // 剩余字符数必须能填满剩下的段：每段至少 1 位、至多 3 位
        int remainLength = s.length() - start;
        int remainSegment = 4 - segmentCount;
        if (remainLength < remainSegment || remainLength > remainSegment * 3) {
            return;
        }

        int segmentValue = 0;
        for (int len = 1; len <= 3; len++) {
            // 越界就不能再切了
            if (start + len > s.length()) {
                break;
            }
            // 多位数不能以 0 开头；更长的段同样以 0 开头，所以直接 break
            if (len > 1 && s.charAt(start) == '0') {
                break;
            }
            // 边加位边算数值，超过 255 后面只会更大，同样 break
            segmentValue = segmentValue * 10 + (s.charAt(start + len - 1) - '0');
            if (segmentValue > 255) {
                break;
            }
            // 记下拼接前的位置，递归回来后原样退回去
            int mark = path.length();
            path.append(s.substring(start, start + len));
            path.append('.');
            backtrack(s, start + len, segmentCount + 1, path);
            path.setLength(mark);
        }
    }
}