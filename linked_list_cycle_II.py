class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        def loop_occur(fast,slow):
            while(fast != slow):
                fast = fast.next
                slow = slow.next

            return fast

        fast = slow = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

            if(fast == slow):
                fast = head
                return loop_occur(fast,slow)

        return None
