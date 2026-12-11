class Solution {
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        // 哑节点：结果链表的头是谁不确定，先挂一个哨兵，最后返回 dummy.next 就行
        ListNode dummy = new ListNode(0);
        // tail 永远指向已合并链表的最后一个节点，新节点直接接在它后面
        ListNode tail = dummy;

        // 两条都还有节点时才需要比较；一条走空就退出，剩下的整段挂上
        while (list1 != null && list2 != null) {
            // 谁小取谁：把较小的节点接到结果尾部，保证非递减
            if (list1.val <= list2.val) {
                tail.next = list1;
                // 先接上，再让 list1 后移；顺序反了就会跳过当前节点
                list1 = list1.next;
            } else {
                tail.next = list2;
                list2 = list2.next;
            }
            // 接完一个节点，尾指针必须前移一格，否则下一轮会把它覆盖掉
            tail = tail.next;
        }

        // 剩下的一条本身有序且已经串好，整段接在尾部即可，不用再逐个比较
        if (list1 != null) {
            tail.next = list1;
        } else {
            tail.next = list2;
        }

        // 哨兵的下一个才是真正的头节点
        return dummy.next;
    }
}