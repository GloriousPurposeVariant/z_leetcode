class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        min_capacity = max(weights)
        max_capacity = sum(weights)
        res = max_capacity
        while min_capacity <= max_capacity:
            mid = min_capacity + (max_capacity - min_capacity) // 2
            total_days = 1
            total_weight = 0
            for weight in weights:
                if total_weight + weight > mid:  # [1,2,3,1,1]
                    total_days += 1
                    total_weight = 0
                total_weight += weight
            if total_days <= days:
                res = mid
                max_capacity = mid - 1
            else:
                min_capacity = mid + 1
        return res


sol = Solution()
print(sol.shipWithinDays([1, 2, 3, 1, 1], 4))
print(sol.shipWithinDays([1,2,3,4,5,6,7,8,9,10], 5))
# [1,2,3,4,5,6,7,8,9,10], 5, 15
