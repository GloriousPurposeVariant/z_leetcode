class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []
        for i in range(len(intervals)):
            start, end = intervals[i]
            if res and start <= res[-1][1]:
                res[-1][1] = max(end, res[-1][1])
                continue
            res.append(intervals[i])
        return res
