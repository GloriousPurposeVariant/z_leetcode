from collections import defaultdict, deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        lock_counter = [0] * numCourses
        unlock_map = defaultdict(list)
        for a, b in prerequisites:
            unlock_map[b].append(a)
            lock_counter[a] += 1
        
        done = 0
        queue = deque(idx for idx in range(numCourses) if lock_counter[idx] == 0)
        while queue:
            course = queue.popleft()
            done += 1
            for nxt in unlock_map[course]:
                lock_counter[nxt] -= 1
                if lock_counter[nxt] == 0:
                    queue.append(nxt)
        return done == numCourses

numCourses1 = 2
prerequisites1 = [[1, 0]]
numCourses2 = 2
prerequisites2 = [[1, 0], [0, 1]]
sol = Solution()
print(sol.canFinish(numCourses1, prerequisites1))
print(sol.canFinish(numCourses2, prerequisites2))

tests = [
    (2, [[1,0]], True),
    (1, [], True),
    (3, [], True),
    (4, [[1,0],[2,0],[3,1],[3,2]], True),
    (4, [[1,0],[3,2]], True),
    (2, [[1,0],[1,0]], True),
    (2, [[1,0],[0,1]], False),
    (1, [[0,0]], False),
    (3, [[1,0],[2,1],[0,2]], False),
    (4, [[1,0],[2,1],[1,2],[3,2]], False),
]
sol = Solution()
for n, pre, expected in tests:
    print(sol.canFinish(n, pre) == expected, n, pre)
            
            
        