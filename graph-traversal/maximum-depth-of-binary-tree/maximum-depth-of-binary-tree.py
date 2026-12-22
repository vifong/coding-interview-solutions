# Maximum Depth of Binary Tree (Graph traversal, Easy)
# https://firecode.io/problems/py/maximum-depth-of-binary-tree?ref=gh

from typing import Optional
from TreeNode import TreeNode

class Solution:
    def max_depth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left_depth = self.max_depth(root.left) + 1
        right_depth = self.max_depth(root.right) + 1

        return max(left_depth, right_depth)
