# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def valid_tree(node: TreeNode | None, low, high):
            if not node:
                return True
            return low < node.val < high and valid_tree(node.left, low, node.val) and valid_tree(
                node.right, node.val, high)

        return valid_tree(root, float('-inf'), float('inf'))


node_1 = TreeNode(5)
node_2 = TreeNode(4)
node_3 = TreeNode(6)
node_4 = TreeNode(3)
node_5 = TreeNode(7)
node_1.left = node_2
node_1.right = node_3
node_3.left = node_4
node_3.right = node_5
# [5,4,6,null,null,3,7]
sol = Solution()
print(sol.isValidBST(node_1))
