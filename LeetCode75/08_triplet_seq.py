# 334. Increasing Triplet Subsequence


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        if n < 3:
            return False
        min_left_idx: list[int | None] = [0] * n
        max_right_idx: list[int | None] = [0] * n
        min_idx = None
        max_idx = None
        for i in range(n):
            min_left_idx[i] = min_idx
            if min_idx is None or (min_idx is not None and nums[min_idx] > nums[i]):
                min_idx = i
        for k in range(n - 1, -1, -1):
            max_right_idx[k] = max_idx
            if max_idx is None or (max_idx is not None and nums[k] > nums[max_idx]):
                max_idx = k
        for j in range(n):
            i = min_left_idx[j]
            k = max_right_idx[j]
            if i is None or k is None:
                continue
            if nums[i] < nums[j] < nums[k] and i < j < k:
                return True
        return False
    
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        if n < 3:
            return False
        first = float('inf')
        second = float('inf')
        for num in nums:
            if num <= first:
                first = num
            elif num <= second:
                second = num
            else:
                return True
        return False
# nums = [2, 1, 5, 0, 4, 6]
        # 0, 1, 2, 3, 4, 5
# [5, 5, 5, 5, 5, None]
#  0, 1, 2, 3, 4, 5
# [None, 0, 1, 1, 3, 3]
#     0, 1, 2, 3, 4, 5
# [[None, 2, 6], [0, 2, 6], [1, 5, 6]]
#          i  j  k

sol = Solution()
print(sol.increasingTriplet([2, 1, 5, 0, 4, 6]))
