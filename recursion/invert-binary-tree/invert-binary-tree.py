# Invert Binary Tree (Recursion, Easy)
# https://firecode.io/problems/py/invert-binary-tree?ref=gh

from typing import Optional

from TreeNode import TreeNode

class Solution:
    def mirror_tree(self, root: TreeNode) -> Optional[TreeNode]:
        if not root:
            return None

        self.mirror_tree(root.left)
        self.mirror_tree(root.right)

        root.left, root.right = root.right, root.left
        return root
