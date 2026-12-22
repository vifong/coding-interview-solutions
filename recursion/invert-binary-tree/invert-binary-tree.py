# Invert Binary Tree (Recursion, Easy)
# https://firecode.io/problems/py/invert-binary-tree?ref=gh

from typing import Optional

from TreeNode import TreeNode

class Solution:
    def mirror_tree(self, root: TreeNode) -> Optional[TreeNode]:
        if not root:
            return None

        left_inverted = self.mirror_tree(root.left)
        right_inverted = self.mirror_tree(root.right)

        root.left = right_inverted
        root.right = left_inverted

        return root
