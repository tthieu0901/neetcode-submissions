class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        def isOverlap(a, b): return (a[0] <= b[1] and a[1] >= b[0])
        def merge(a, b): return [min(a[0], b[0]), max(a[1], b[1])]

        intervals.sort()
        newList = []
        for interval in intervals:
            if len(newList) == 0 or not isOverlap(interval, newList[-1]):
                newList.append(interval)
            else:
                newList[-1] = merge(newList[-1], interval)

        return newList
    