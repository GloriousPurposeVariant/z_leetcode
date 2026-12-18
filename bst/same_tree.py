# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def check_same(node1: TreeNode | None, node2: TreeNode | None):
            if not (node1 or node2):
                return True
            if node1 and not node2 or not node1 and node2:
                return False
            left_same = check_same(node1.left, node2.left)
            right_same = check_same(node1.right, node2.right)
            return node1.val == node2.val and left_same and right_same

        return check_same(p, q)
