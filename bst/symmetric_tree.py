# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# class Solution:
#     def isSymmetric(self, root: TreeNode | None) -> bool:
#         def check_symmetry(node1: TreeNode | None, node2: TreeNode | None):
#             if not (node1 or node2):
#                 return True
#             if node1 and not node2 or not node1 and node2:
#                 return False
#             outer = check_symmetry(node1.left, node2.right)
#             inner = check_symmetry(node1.right, node2.left)
#             return node1.val == node2.val and outer and inner
#
#         return check_symmetry(root.left, root.right)

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root: return True
        q = deque([(root.left, root.right)])
        while q:
            node1, node2 = q.popleft()
            if not (node1 or node2):
                continue
            if node1 and not node2 or not node1 and node2:
                return False
            if node1.val != node2.val:
                return False
            q.append((node1.left, node2.right))  # Outer
            q.append((node1.right, node2.left))  # Inner

        return True
