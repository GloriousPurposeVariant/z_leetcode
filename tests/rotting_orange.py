from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        EMPTY, FRESH, ROTTEN = 0, 1, 2
        m, n = len(grid), len(grid[0])
        fresh_orange_count = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == FRESH:
                    fresh_orange_count += 1
                elif grid[i][j] == ROTTEN:
                    q.append((i, j))

        if fresh_orange_count == 0:
            return 0

        time_taken = -1
        while q:
            time_taken += 1
            q_size = len(q)
            for _ in range(q_size):
                i, j = q.popleft()
                for i_diff, j_diff in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    r, c = i + i_diff, j + j_diff
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == FRESH:
                        fresh_orange_count -= 1
                        grid[r][c] = ROTTEN
                        q.append((r, c))

        return -1 if fresh_orange_count else time_taken


sol = Solution()
print(sol.orangesRotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))  # 4
print(sol.orangesRotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]))  # -1
print(sol.orangesRotting([[0, 2]]))  # 0
