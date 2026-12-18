class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                pop_index = stack.pop()
                res[pop_index] = i - pop_index
            stack.append(i)
        return res


sol = Solution()
print(sol.dailyTemperatures([73, 72, 75]))  # [2, 1, 0]
print(sol.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # [1,1,4,2,1,1,0,0]
print(sol.dailyTemperatures([30, 40, 50, 60]))  # [1,1,1,0]
print(sol.dailyTemperatures([30, 60, 90]))  # [1,1,0]
