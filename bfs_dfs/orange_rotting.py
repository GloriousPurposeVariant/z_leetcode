from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        EMPTY, FRESH, ROTTEN = 0, 1, 2
        m, n = len(grid), len(grid[0])
        fresh_orange = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == ROTTEN:
                    q.append((i, j))
                elif grid[i][j] == FRESH:
                    fresh_orange += 1

        if fresh_orange == 0:
            return 0

        number_of_mins = -1
        while q:
            q_size = len(q)
            number_of_mins += 1
            for _ in range(q_size):
                i, j = q.popleft()
                for r, c in [(i, j + 1), (i + 1, j), (i, j - 1), (i - 1, j)]:
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == FRESH:
                        grid[r][c] = ROTTEN
                        q.append((r, c))
                        fresh_orange -= 1

        if fresh_orange:
            return -1
        else:
            return number_of_mins

sol = Solution()
print(sol.orangesRotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))  # 4
print(sol.orangesRotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]))  # -1
print(sol.orangesRotting([[0, 2]]))  # 0