class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        result = head = ListNode()
        carry = 0
        
        while(l1 != None and l2 != None):
            temp = l1.val + l2.val + carry
            carry = temp // 10
            result.next = ListNode(temp % 10)
            result = result.next
            l1 = l1.next
            l2 = l2.next

        if l1:
            while l1:
                temp = l1.val + carry
                carry = temp // 10
                result.next = ListNode(temp % 10)
                result = result.next
                l1 = l1.next

        elif l2:
            while l2:
                temp = l2.val + carry
                carry = temp // 10
                result.next = ListNode(temp % 10)
                result = result.next
                l2 = l2.next

        if carry:
            result.next = ListNode(carry)

        return head.next
