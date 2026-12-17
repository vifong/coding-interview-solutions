# Maximum Depth of Binary Tree (Graph traversal, Easy)
# https://firecode.io/problems/py/maximum-depth-of-binary-tree?ref=gh

from typing import Optional
from TreeNode import TreeNode

class Solution:
    def max_depth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        return max(self.max_depth(root.left) + 1, self.max_depth(root.right) + 1)
