/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        // 哑结点占住结果链表的头，省掉“第一个节点”的特判
        ListNode dummy = new ListNode(0);
        // tail 始终指向结果链表最后一个节点，新节点往它后面挂
        ListNode tail = dummy;
        // carry 是上一位传下来的进位，只可能是 0 或 1
        int carry = 0;

        // 两条链表没走完，或者还有进位没处理，就继续算
        while (l1 != null || l2 != null || carry != 0) {
            // 这一位的和先放上进位
            int sum = carry;

            // l1 还有位就取出来，取完往后走一步；走空了就按 0 算
            if (l1 != null) {
                sum = sum + l1.val;
                l1 = l1.next;
            }

            // l2 同理：取当前位，然后后移
            if (l2 != null) {
                sum = sum + l2.val;
                l2 = l2.next;
            }

            // 和的个位才是这一位的数字，节点只能存一位
            int digit = sum % 10;
            // 新建节点挂到结果链表尾部，tail 跟着后移
            tail.next = new ListNode(digit);
            tail = tail.next;

            // 十位留作进位，交给下一轮
            carry = sum / 10;
        }

        // 哑结点是假的，真头在它的 next 上
        return dummy.next;
    }
}