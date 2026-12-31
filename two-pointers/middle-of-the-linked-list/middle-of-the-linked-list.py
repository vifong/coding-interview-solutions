# Middle of the Linked List (Two pointers, Easy)
# https://firecode.io/problems/py/middle-of-the-linked-list?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def middle_node(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        slow = head
        fast = head.next

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow.next
