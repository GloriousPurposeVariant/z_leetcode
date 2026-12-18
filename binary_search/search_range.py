class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = 0
        n = len(nums)
        r = n - 1
        res = [-1, -1]
        while l <= r:  # left most
            mid = l + (r - l) // 2
            if nums[mid] == target:
                res[0] = mid
                r = mid - 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        if res[0] == -1: return res
        l = 0
        r = n - 1
        while l <= r:  # right most
            mid = l + (r - l) // 2
            if nums[mid] == target:
                res[1] = mid
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        return res


sol = Solution()
print(sol.searchRange([5, 7, 7, 7, 8, 8, 10], 7))
print(sol.searchRange([5, 7, 7, 8, 8, 10], 8))
print(sol.searchRange([5, 7, 7, 8, 8, 8, 10], 8))
print(sol.searchRange([5, 7, 7, 8, 8, 8, 10], 1))

#  [5,7,7,8,8,10], target = 8
# Output: [3,4]
#  [5,7,7,8,8, 8,10], target = 8
# Output: [3,5]
