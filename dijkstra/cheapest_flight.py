import heapq
from collections import defaultdict


class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int,
                          k: int) -> int:
        # Dijkstra
        # edges = defaultdict(list)
        # for f, t, p in flights:
        #     edges[f].append((t, p))
        # min_heap = [[0, src, 0]]
        # visited = {}
        # while min_heap:
        #     cost, node, stops = heapq.heappop(min_heap)
        #     if node == dst:
        #         return cost
        #
        #     if stops > k:
        #         continue
        #
        #     if node in visited and visited[node] <= stops:
        #         continue
        #     visited[node] = stops
        #
        #     for node2, cost2 in edges[node]:
        #         heapq.heappush(min_heap, [cost + cost2, node2, stops + 1])
        #
        #     return -1
        # Bellman-Ford
        prices = [float('inf')] * n
        prices[src] = 0
        for _ in range(k + 1):
            temp_prices = list(prices)
            for s, d, p in flights:

                if prices[s] == float('inf'):
                    continue
                if prices[s] + p < temp_prices[d]:
                    temp_prices[d] = prices[s] + p

            prices = temp_prices
        return -1 if prices[dst] == float('inf') else prices[dst]

