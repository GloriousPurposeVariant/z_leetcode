import math


class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left = 1
        right = max(nums)
        res = 0
        while left <= right:
            mid = left + (right - left) // 2
            total = 0
            for num in nums:
                total += math.ceil(num / mid)
            if total <= threshold:
                res = mid
                right = mid - 1
            else:
                left = mid + 1
        return res


sol = Solution()
print(sol.smallestDivisor([1, 2, 5, 9], 6))  # 5
print(sol.smallestDivisor([44, 22, 33, 11, 1], 5))  # 44
