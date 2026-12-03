class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        t1 = head
        count = 0

        while t1:
            t1 = t1.next
            count += 1

        if count == n:
            return head.next

        count = count - n
        t1 = head

        for i in range(count - 1):
            t1 = t1.next

        t2 = t1.next
        t1.next = t2.next
        t2.next = None

        return head
