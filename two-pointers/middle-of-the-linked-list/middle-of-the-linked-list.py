# Middle of the Linked List (Two pointers, Easy)
# https://firecode.io/problems/py/middle-of-the-linked-list?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def middle_node(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # fast & slow pointers
        slow = head.next
        
        if not slow:
            return head

        fast = head.next.next
        if not fast:
            return head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow
