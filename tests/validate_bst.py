# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def isValid(node: TreeNode | None, min_limit, max_limit):
            if not node: return True
            left_valid = isValid(node.left, min_limit, node.val)
            right_valid = isValid(node.right, node.val, max_limit)
            return min_limit < node.val < max_limit and left_valid and right_valid
        return isValid(root, float('-inf'), float('inf'))
