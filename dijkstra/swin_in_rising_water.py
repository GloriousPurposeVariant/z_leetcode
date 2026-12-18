import heapq


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = set()
        min_heap = [(grid[0][0], 0, 0)]  # cost, i, j
        while min_heap:
            cost, i, j = heapq.heappop(min_heap)
            if (i, j) in visited:
                continue
            visited.add((i, j))
            if (i, j) == (m - 1, n - 1):
                return cost
            for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and (r, c) not in visited:
                    new_cost = max(cost, grid[r][c])
                    heapq.heappush(min_heap, (new_cost, r, c))
        return 0
