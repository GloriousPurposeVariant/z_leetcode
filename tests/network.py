import heapq

from collections import defaultdict


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u, v, w in times:
            edges[u].append((w, v))

        t = 0
        visited = set()
        min_heap = [(0, k)]
        while min_heap:
            w1, n1 = heapq.heappop(min_heap)
            if n1 in visited:
                continue
            visited.add(n1)
            t = max(t, w1)
            for w2, n2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(min_heap, (w2 + w1, n2))

        return t if len(visited) == n else -1