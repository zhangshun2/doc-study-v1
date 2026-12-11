class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        // 先挂一个假头：这样待删结点即使是原头结点，也一定存在前驱
        ListNode dummy = new ListNode(0);
        dummy.next = head;

        // 快慢指针都从假头出发，slow 天然比真实头结点靠前一格
        ListNode fast = dummy;
        ListNode slow = dummy;

        // 快指针单独先走 n 步，把「倒数第 n」变成「两指针相差 n」
        for (int step = 0; step < n; step++) {
            fast = fast.next;
        }

        // 快慢同速前进，直到快指针停在最后一个结点（不是停在 null 之后）
        // 这样 slow 会恰好停在待删结点的前一个，而不是待删结点本身
        while (fast.next != null) {
            fast = fast.next;
            slow = slow.next;
        }

        // 此时 slow.next 就是要删的结点，让前驱直接跨过它
        slow.next = slow.next.next;

        // 删的若正好是原头结点，dummy.next 已经自动指向新的头
        return dummy.next;
    }
}