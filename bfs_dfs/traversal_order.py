# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []
        res = []
        q = deque([root])
        while q:
            sub_res = []
            for _ in range(len(q)):
                node = q.popleft()
                sub_res.append(node.val)
                left, right = node.left, node.right
                if left:
                    q.append(left)
                if right:
                    q.append(right)
            res.append(sub_res)
        return res


node_1 = TreeNode(3)
node_2 = TreeNode(9)
node_3 = TreeNode(20)
node_4 = TreeNode(15)
node_5 = TreeNode(7)
node_6 = TreeNode(12)
node_7 = TreeNode(8)
node_8 = TreeNode(99)

node_1.left = node_2
node_1.right = node_3
node_3.left = node_4
node_3.right = node_5
node_2.left = node_6
node_2.right = node_7
node_4.right = node_8

sol = Solution()
print(sol.levelOrder(node_1))  # [[3],[9,20],[15,7]]
