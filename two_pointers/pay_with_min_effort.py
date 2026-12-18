import heapq


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m, n = len(heights), len(heights[0])
        min_heap = [(0, 0, 0)]  # effort, i, j
        visited = set()
        while min_heap:
            effort, i, j = heapq.heappop(min_heap)
            if (i, j) in visited:
                continue
            visited.add((i, j))
            if (i, j) == (m - 1, n - 1):
                return effort
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and (r, c) not in visited:
                    max_height = max(effort, abs(heights[r][c] - heights[i][j]))
                    heapq.heappush(min_heap, (max_height, r, c))

        return 0
