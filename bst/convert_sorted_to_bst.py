class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def place(l:int, r:int):
            if l > r: return None
            m = l + (r - l) // 2
            node = TreeNode(nums[m])
            node.left = place(l, m - 1)
            node.right = place(m + 1, r)
            return node

        n = len(nums)
        return place(0, n - 1)
