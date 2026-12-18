import heapq


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m, n = len(heights), len(heights[0])
        min_heap = [[0, 0, 0]]  # diff, r, c
        visited = set()
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        while min_heap:
            diff, r, c = heapq.heappop(min_heap)

            if (r, c) in visited:
                continue

            visited.add((r, c))

            if (r, c) == (m - 1, n - 1):
                return diff

            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                if (
                        new_r < 0 or new_r >= m or
                        new_c < 0 or new_c >= n or
                        (new_r, new_c) in visited
                ):
                    continue
                new_diff = max(diff, abs(heights[r][c] - heights[new_r][new_c]))
                heapq.heappush(min_heap, [new_diff, new_r, new_c])

