# 605. Can Place Flowers
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        count = 0
        flower_len = len(flowerbed)
        for i in range(flower_len):
            right_valid = i == flower_len - 1 or flowerbed[i + 1] == 0
            left_valid = i == 0 or flowerbed[i - 1] == 0
            if flowerbed[i] == 0 and left_valid and right_valid:
                flowerbed[i] = 1
                count += 1
                if count == n:
                    return True
        return count == n


sol = Solution()
print(sol.canPlaceFlowers([0, 0, 0, 0, 0, 1, 0, 0], 0))
# print(sol.canPlaceFlowers([1, 0, 0, 0, 1], 1))
# print(sol.canPlaceFlowers([1, 0, 0, 0, 1], 2))
# print(sol.canPlaceFlowers([0], 1))
# print(sol.canPlaceFlowers([0], 0))
# print(sol.canPlaceFlowers([1], 1))
# print(sol.canPlaceFlowers([0], 2))
