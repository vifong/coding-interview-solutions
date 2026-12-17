# Size of Binary Tree (Recursion, Easy)
# https://firecode.io/problems/py/size-of-binary-tree?ref=gh

from TreeNode import TreeNode
from collections import deque

class Solution:
    def size(self, root: TreeNode) -> int:
        # Can do BFS or DFS traversal to count nodes.
        return self._dfs_iterative(root)
        # return self._dfs_recursive(root)
        # return self._bfs_iterative(root)

    def _dfs_iterative(self, root: TreeNode) -> int:
        stack = [root]
        count = 0

        while stack:
            node = stack.pop()
            if not node:
                continue
            count += 1
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

        return count

    def _dfs_recursive(self, root: TreeNode) -> int:
        if not root:
            return 0

        left_size = self._dfs_recursive(root.left)
        right_size = self._dfs_recursive(root.right)

        return 1 + left_size + right_size
    
    def _bfs_iterative(self, root: TreeNode) -> int:
        queue = deque([root])
        count = 0

        while queue:
            node = queue.popleft()
            if not node:
                continue
            count += 1
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return count
