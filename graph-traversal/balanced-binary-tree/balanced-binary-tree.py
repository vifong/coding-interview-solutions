# Balanced Binary Tree (Graph traversal, Easy)
# https://firecode.io/problems/py/balanced-binary-tree?ref=gh

from typing import Optional
from TreeNode import TreeNode

class Solution:
    def is_balanced(self, root: Optional[TreeNode]) -> bool:
        return self._is_balanced(root)[0]

    def _is_balanced(self, root: Optional[TreeNode]) -> tuple[bool, int]:
        if not root:
            return (True, 0)

        is_left_balanced, left_height = self._is_balanced(root.left)
        is_right_balanced, right_height = self._is_balanced(root.right)
        is_full_balanced = (
            is_left_balanced and 
            is_right_balanced and 
            (abs(left_height - right_height) <= 1)
        )

        return is_full_balanced, max(left_height, right_height) + 1
