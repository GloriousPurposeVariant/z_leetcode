import heapq


class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if grid[0][0] == 1:
            return -1
        if m == 1 and n == 1 and grid[0][0] == 0:
            return 1
        visited = set()
        start_f = 1 + max(abs((m - 1) - 0), abs((n - 1) - 0))
        min_heap = [(start_f, 1, 0, 0)]
        while min_heap:
            f, step, i, j = heapq.heappop(min_heap)
            if (i, j) in visited:
                continue
            visited.add((i, j))
            if (i, j) == (m - 1, n - 1):
                return step

            for dr, dc in [
                (0, 1),
                (1, 0),
                (-1, 0),
                (0, -1),
                (-1, 1),
                (1, -1),
                (-1, -1),
                (1, 1),
            ]:
                r, c = i + dr, j + dc
                if (
                    0 <= r < m
                    and 0 <= c < n
                    and grid[r][c] != 1
                    and (r, c) not in visited
                ):
                    g_next = step + 1
                    if (r, c) == (m - 1, n - 1):
                        return g_next
                    f = g_next + max(abs((m - 1) - r), abs((n - 1) - c))
                    heapq.heappush(min_heap, (f, g_next, r, c))
        return -1


sol = Solution()
print(sol.shortestPathBinaryMatrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))
print(sol.shortestPathBinaryMatrix([[1, 0, 0], [1, 1, 0], [1, 1, 0]]))
print(sol.shortestPathBinaryMatrix([[0, 1], [1, 0]]))
# Input: grid = [[0,0,0],[1,1,0],[1,1,0]]
# Output: 4
