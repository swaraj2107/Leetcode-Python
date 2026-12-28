import random

class Solution:
    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        result = self.head.val
        current = self.head.next
        i = 2
        
        while current:
            if random.randint(1, i) == 1:
                result = current.val
            
            current = current.next
            i += 1
            
        return result
