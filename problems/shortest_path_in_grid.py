def shortest_path(grid):
    from collections import deque
    if not grid or not grid[0]:return -1
    m, n = len(grid), len(grid[0])
    if grid[0][0] == "1" or grid[m-1][n-1] == "1": return -1
    queue = deque([(0, 0, 0)]) # step, i, j
    visited = set()
    while queue:
        step, r, c = queue.popleft()
        if (r, c) in visited:
            continue
        visited.add((r, c))
        if (r, c) == (m -1, n -1):
            return step
        
        for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
            i, j = r + dr, c + dc
            if 0 <= i < m and 0 <= j < n and (i, j) not in visited and grid[i][j] != '1':
                queue.append((step + 1, i, j))
    return -1

print(shortest_path([
  "000",
  "110",
  "000"
])) # 4

print(shortest_path([
  "01",
  "10"
]))  # -1
            