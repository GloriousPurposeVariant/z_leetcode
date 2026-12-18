class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # res = 0
        # nums.sort()
        # seen = set()
        # count = 0
        # for r in range(len(nums)):
        #     if nums[r] in seen:
        #         continue
        #     seen.add(nums[r])
        #     if r and abs(nums[r] - nums[r - 1]) > 1:
        #         count = 1
        #     else:
        #         count += 1
        #     res = max(res, count)
        # return res
        num_set = set(nums)
        max_count = 0
        for num in num_set:
            if num - 1 in num_set:
                continue
            count = 1
            next_num = num + 1
            while next_num in num_set:
                count += 1
                next_num += 1
            max_count = max(max_count, count)
        return max_count


sol = Solution()
print(sol.longestConsecutive([100, 4, 200, 1, 3, 2]))  # 4
print(sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # 9
print(sol.longestConsecutive([1, 5, 6, 7, 8]))  # 4
