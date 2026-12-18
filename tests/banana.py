import math


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        min_speed = 1
        max_speed = max(piles)
        res = float('inf')
        while min_speed < max_speed:
            mid_speed = min_speed + (max_speed - min_speed) // 2
            req_hours = 0
            for pile in piles:
                req_hours += math.ceil(pile / mid_speed)
            if req_hours <= h:
                res = min(res, mid_speed)
                max_speed = mid_speed
            else:
                min_speed = mid_speed + 1
        return res if res != float('inf') else min_speed


sol = Solution()
print(sol.minEatingSpeed([3, 6, 7, 11], 8))
print(sol.minEatingSpeed([30, 11, 23, 4, 20], 5))
