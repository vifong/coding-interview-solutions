# Same Tree (Graph traversal, Easy)
# https://firecode.io/problems/py/same-tree?ref=gh

from typing import Optional
from TreeNode import TreeNode

class Solution:
    def is_same_tree(self, first_tree: Optional[TreeNode], second_tree: Optional[TreeNode]) -> bool:
        if not first_tree and not second_tree:
            return True

        if (first_tree and not second_tree) or (not first_tree and second_tree):
            return False
            
        if first_tree.data != second_tree.data:
            return False

        left_same = self.is_same_tree(first_tree.left, second_tree.left)
        right_same = self.is_same_tree(first_tree.right, second_tree.right)
        return left_same and right_same
