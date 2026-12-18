class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices) <= 1: return 0
        min_price = prices[0]
        max_profit = 0
        for price in prices:
            max_profit = max(max_profit, price - min_price)
            min_price = price if price < min_price else min_price

        return max_profit


sol = Solution()
print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # 5
print(sol.maxProfit([7, 6, 4, 3, 1]))  # 0
