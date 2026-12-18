# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        if not root: return -1
        res, counter = 0, 0
        def traverse(node):
            nonlocal counter, res
            if node.left:
                traverse(node.left)
            if counter >= k:
                return
            counter += 1
            if counter == k:
                res = node.val
                return
            if node.right:
                traverse(node.right)
        traverse(root)
        return res
