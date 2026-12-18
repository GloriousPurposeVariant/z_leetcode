import math


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        min_speed = 1
        max_speed = max(piles)
        res = 0
        while min_speed <= max_speed:
            mid = min_speed + (max_speed - min_speed) // 2
            total_time = 0
            for pile in piles:
                total_time += math.ceil(pile / mid)
            if total_time <= h:
                res = mid
                max_speed = mid - 1
            else:
                min_speed = mid + 1
        return res


sol = Solution()
print(sol.minEatingSpeed([3, 6, 7, 11], 8))
print(sol.minEatingSpeed([30, 11, 23, 4, 20], 5))
