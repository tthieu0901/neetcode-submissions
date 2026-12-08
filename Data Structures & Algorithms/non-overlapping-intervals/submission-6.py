class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        def isOverlap(a, b): return a[0] < b[1] and a[1] > b[0]
        intervals.sort()
        n = len(intervals)

        prev = 0
        remove = 0
        for i in range(1, len(intervals)):
            if isOverlap(intervals[prev], intervals[i]):
                if intervals[prev][1] > intervals[i][1]:
                    prev = i
                remove += 1
            else:
                prev = i

        return remove 
