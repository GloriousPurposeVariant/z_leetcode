import heapq


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        min_heap = []
        for x, y in points:
            value = (x ** 2 + y ** 2) ** 0.5
            heapq.heappush(min_heap, [-value, x, y])
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        return [[x, y] for _, x, y in min_heap]


sol = Solution()
print(sol.kClosest([[1, 3], [-2, 2]], 1))  # [[-2,2]]
print(sol.kClosest([[3, 3], [5, -1], [-2, 4]], 2))  # [[3,3],[-2,4]]
