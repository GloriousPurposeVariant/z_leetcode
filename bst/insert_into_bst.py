# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root: return TreeNode(val)
        def find_and_replace(node: TreeNode | None):
            if node.val > val:
                if node.left:
                    find_and_replace(node.left)
                else:
                    node.left = TreeNode(val)
            else:
                if node.right:
                    find_and_replace(node.right)
                else:
                    node.right = TreeNode(val)

        find_and_replace(root)
        return root

class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root: return TreeNode(val)
        node = root
        while node:
            if node.val > val:
                if node.left:
                    node = node.left
                else:
                    node.left = TreeNode(val)
                    break
            else:
                if node.right:
                    node = node.right
                else:
                    node.right = TreeNode(val)
                    break
        return root
