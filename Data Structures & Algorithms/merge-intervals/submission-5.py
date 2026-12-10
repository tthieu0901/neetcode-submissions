class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        def merge(a, b): return [min(a[0], b[0]), max(a[1], b[1])]
        intervals.sort()

        res = [intervals[0]]
        for i in range(1, len(intervals)):
            if intervals[i][0] <= res[-1][1]:
                res[-1] = merge(intervals[i], res[-1])
            else:
                res.append(intervals[i])

        return res