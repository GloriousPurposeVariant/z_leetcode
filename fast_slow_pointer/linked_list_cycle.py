# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True

        return False


node_3 = ListNode(3)
node_2 = ListNode(2)
node_0 = ListNode(0)
node_m4 = ListNode(-4)
node_3.next = node_2
node_2.next = node_0
node_0.next = node_m4
node_m4.next = node_2

sol = Solution()
print(sol.hasCycle(node_3))
