# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        if not root: return False
        q = deque([[(root.left, root, 1), (root.right, root, 1)]])
        cousins_found = []
        while q:
            nodes = q.popleft()
            next_nodes = []
            for node_val in nodes:
                node, parent, depth = node_val
                if not node:
                    continue
                if node.val == x or node.val == y:
                    cousins_found.append((node, parent, depth))
                    if len(cousins_found) == 2:
                        left_cousin, right_cousin = cousins_found[0], cousins_found[1]
                        node_left, node_left_parent, left_depth = left_cousin
                        node_right, node_right_parent, right_depth = right_cousin
                        return node_left_parent.val != node_right_parent.val and left_depth == right_depth
                if node.left:
                    next_nodes.append((node.left, node, depth + 1))
                if node.right:
                    next_nodes.append((node.right, node, depth + 1))
            if next_nodes: q.append(next_nodes)
        return False


class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        if not root: return False
        cousins = []

        def check_cousin_dfs(node, parent, depth):
            if node.val in [x, y]:
                cousins.append((node, parent, depth))
                if len(cousins) == 2:
                    return
            if node.left:
                check_cousin_dfs(node.left, node, depth + 1)
            if node.right:
                check_cousin_dfs(node.right, node, depth + 1)

        check_cousin_dfs(root, None, 0)
        if len(cousins) == 2:
            left_cousin, right_cousin = cousins[0], cousins[1]
            node_left, node_left_parent, left_depth = left_cousin
            node_right, node_right_parent, right_depth = right_cousin
            if not node_left_parent or not node_right_parent: return False
            return node_left_parent.val != node_right_parent.val and left_depth == right_depth

        return False

class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        if not root: return False
        cousins = []
        stack: list[tuple[TreeNode, TreeNode|None, int]] = [(root, None, 0)]

        while stack:
            node, parent, depth = stack.pop()
            if node.val == x or node.val == y:
                cousins.append((node, parent, depth))
                if len(cousins) == 2:
                    (_, left_parent, left_depth), (_, right_parent, right_depth) = cousins
                    if not left_parent or not right_parent:
                        return False
                    return left_parent is not right_parent and left_depth == right_depth
            if node.left:
                stack.append((node.left, node, depth + 1))
            if node.right:
                stack.append((node.right, node, depth + 1))

        return False

