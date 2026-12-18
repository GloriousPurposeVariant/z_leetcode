from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        curr = queue.popleft()
        if i < len(values) and values[i] is not None:
            curr.left = TreeNode(values[i])
            queue.append(curr.left)
        i += 1
        if i < len(values) and values[i] is not None:
            curr.right = TreeNode(values[i])
            queue.append(curr.right)
        i += 1
    return root


def to_list(root: TreeNode | None) -> list[int | None]:
    if not root:
        return []
    result: list[int | None] = []
    queue = deque([root])
    while queue:
        curr = queue.popleft()
        if curr is None:
            result.append(None)
        else:
            result.append(curr.val)
            queue.append(curr.left)
            queue.append(curr.right)
    while result and result[-1] is None:
        result.pop()
    return result


class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if not root:
            return root
        
        

        return root


def build_successor_with_right_child_case() -> tuple[TreeNode, list[int | None]]:
    """
    BST where deleting 12 uses inorder successor 30, and 30 has right child 35:
          20
         /  \
       11    40
         \\   /
         12 32
        / \\ /
       10 14 30
               \
                35
    Delete 12 -> 14 becomes 12's replacement, 30 stays in place.
    Let's test deleting 20 (root) or 40 instead so successor has a right child:
          20
         /  \
       11    50
         \\   /
         12 32
        / \\ /
       10 14 30
               \
                35
    Delete 50: successor of 50's right? No right child on 50 here.
    Use this valid BST:
          20
         /  \
       11    40
         \\   /  \
         12 30   60
             \
              35
    Delete 20: inorder successor in right subtree (40 -> 30 -> none left) is 30,
    and 30 has right child 35.
    """
    n35 = TreeNode(35)
    n30 = TreeNode(30, left=None, right=n35)
    n60 = TreeNode(60)
    n40 = TreeNode(40, left=n30, right=n60)

    n10 = TreeNode(10)
    n14 = TreeNode(14)
    n12 = TreeNode(12, left=n10, right=n14)
    n11 = TreeNode(11, left=None, right=n12)

    root = TreeNode(20, left=n11, right=n40)
    expected = [30, 11, 40, None, 12, 35, 60, 10, 14]
    return root, expected


def run_tests() -> None:
    sol = Solution()

    # 1. Standard LeetCode example: delete 3 (has left=2, right=4)
    t1 = build_tree([5, 3, 6, 2, 4, None, 7])
    out1 = sol.deleteNode(t1, 3)
    print("Test 1 (delete 3):  got =", to_list(out1), "| expected = [5, 4, 6, 2, None, None, 7]")

    # 2. Successor (30) has a right child (35), deleting root 20
    t2, exp2 = build_successor_with_right_child_case()
    out2 = sol.deleteNode(t2, 20)
    print("Test 2 (delete 20): got =", to_list(out2), "| expected =", exp2)

    # 3. Direct right child is the inorder successor (delete 3 where right=4 has no left)
    t3 = build_tree([5, 3, 6, None, 4])
    out3 = sol.deleteNode(t3, 3)
    print("Test 3 (delete 3):  got =", to_list(out3), "| expected = [5, 4, 6]")

    # 4. Key not present in tree
    t4 = build_tree([5, 3, 6, 2, 4, None, 7])
    out4 = sol.deleteNode(t4, 99)
    print("Test 4 (missing 99): got =", to_list(out4), "| expected = [5, 3, 6, 2, 4, None, 7]")


if __name__ == "__main__":
    run_tests()