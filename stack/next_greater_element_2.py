class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = []
        n = len(nums)
        res = [-1] * n
        for idx in range(2 * n):
            i = idx % n
            while stack and nums[stack[-1]] < nums[i]:
                res[stack[-1]] = nums[i]
                stack.pop()
            stack.append(i)
        return res


sol = Solution()
print(sol.nextGreaterElements([1, 2, 1]))  # [2,-1,2]
print(sol.nextGreaterElements([1, 1, 2, 1]))  # [2,-1,2]
