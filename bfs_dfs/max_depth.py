# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # DFS
    # def maxDepth(self, root: TreeNode | None) -> int:
    #     if not root:
    #         return 0
    #     left = self.maxDepth(root.left)
    #     right = self.maxDepth(root.right)
    #     return max(left, right) + 1

    # BFS
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        queue = [root]
        depth = 0
        while queue:
            depth +=1
            next_level = []
            for node in queue:
                if node.left:
                    next_level.append(node.left)
                if node.right:
                    next_level.append(node.right)
            queue = next_level
        return depth