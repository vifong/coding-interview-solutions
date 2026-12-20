# Middle of the Linked List (Two pointers, Easy)
# https://firecode.io/problems/py/middle-of-the-linked-list?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def middle_node(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head :
            return None

        if not head.next:
            return head

        # if not head.next.next:
        #     return head.next

        slow = head.next
        fast = head.next.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow
