from collections import deque


class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        visited = set()
        queue = deque([(0, k, 0, 0)])
        while queue:
            cost, remaining, i, j = queue.popleft()
            
            if (i, j) == (m - 1, n - 1):
                return cost
            
            if (i, j) in visited:
                continue
            visited.add((i, j))

            for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and (r, c) not in visited:
                    if grid[r][c] == 1:
                        if remaining:
                            queue.append((cost + 1, remaining - 1, r, c))
                    else:
                        queue.append((cost + 1, remaining, r, c))
        return -1

        
sol = Solution()
print(sol.shortestPath([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1)) # 6
print(sol.shortestPath([[0,1,1],[1,1,1],[1,0,0]], 1)) # -1
print(sol.shortestPath([[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 0, 0]], 1))  # 6
print(sol.shortestPath([[0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2))  # 5
print(sol.shortestPath([[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 0, 0]], 1), "| expected: 5")
print(sol.shortestPath([[0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2), "| expected: 5")
print(
    sol.shortestPath([[0, 1, 1, 0], [0, 0, 1, 0], [1, 1, 1, 0]], 1),
    "| expected: 5",
)
print(
    sol.shortestPath([[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 1),
    "| expected: 5",
)

print("=====================================================")

class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        if m == 1 and n == 1:
            return 0

        best_remaining = [[-1] * n for _ in range(m)]
        best_remaining[0][0] = k
        queue = deque([(0, k, 0, 0)])
        while queue:
            cost, remaining, i, j = queue.popleft()

            for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n:
                    next_rem = remaining - grid[r][c]
                    if next_rem > best_remaining[r][c]:
                        if (r, c) == (m - 1, n - 1):
                            return cost + 1
                        best_remaining[r][c] = next_rem
                        queue.append((cost + 1, next_rem, r, c))
        return -1


sol = Solution()
print(sol.shortestPath([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1)) # 6
print(sol.shortestPath([[0,1,1],[1,1,1],[1,0,0]], 1)) # -1
print(sol.shortestPath([[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 0, 0]], 1))  # 6
print(sol.shortestPath([[0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2))  # 5
print(sol.shortestPath([[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 0, 0]], 1), "| expected: 5")
print(sol.shortestPath([[0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2), "| expected: 5")
print(
    sol.shortestPath([[0, 1, 1, 0], [0, 0, 1, 0], [1, 1, 1, 0]], 1),
    "| expected: 5",
)
print(
    sol.shortestPath([[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 1),
    "| expected: 5",
)