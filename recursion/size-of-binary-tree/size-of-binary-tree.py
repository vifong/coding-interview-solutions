# Size of Binary Tree (Recursion, Easy)
# https://firecode.io/problems/py/size-of-binary-tree?ref=gh

from TreeNode import TreeNode

class Solution:
    def size(self, root: TreeNode) -> int:
        # iterative dfs
        stack = [root]
        num_nodes = 0
        while stack:
            node = stack.pop()
            if node:
                num_nodes += 1
                stack.append(node.left)
                stack.append(node.right)

        return num_nodes
