import heapq


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        total_cost = 0
        visited = set()
        min_heap = [(0, 0)]  # (cost, node)

        while min_heap:
            cost, u = heapq.heappop(min_heap)
            if u in visited:
                continue
            visited.add(u)
            total_cost += cost
            if len(visited) == len(points):
                return total_cost
            for i in range(len(points)):
                if i in visited:
                    continue
                x1, y1 = points[u]
                x2, y2 = points[i]
                dis = abs(x1 - x2) + abs(y1 - y2)
                heapq.heappush(min_heap, (dis, i))
        return total_cost
