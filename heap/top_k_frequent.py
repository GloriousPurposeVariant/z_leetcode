import heapq

from collections import Counter


class Solution:
    # def topKFrequent(self, nums: list[int], k: int) -> list[int]:
    #     count = Counter(nums)
    #     min_heap = []
    #     for num, frq in count.items():
    #         heapq.heappush(min_heap, (frq, num))
    #         if len(min_heap) > k:
    #             heapq.heappop(min_heap)
    #
    #     return [num for _, num in min_heap]

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        bucket = [[] for _ in range(len(nums) + 1)]
        for num, frq in count.items():
            bucket[frq].append(num)

        res = []
        for i in range(len(bucket) -1, 0, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res


sol = Solution()
print(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
print(sol.topKFrequent([1], 1))  # [1]
print(sol.topKFrequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2))  # [1, 2]
