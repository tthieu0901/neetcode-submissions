class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)

        def isOverlap(a, b):
            return a[0] <= b[1] and a[1] >= b[0]

        def merge(a, b):
            return [min(a[0], b[0]), max(a[1], b[1])]
        
        newList = []
        i = 0
        while i < n and not isOverlap(intervals[i], newInterval) and newInterval[1] >= intervals[i][0]:
            newList.append(intervals[i])
            i += 1

        if i == n:
            newList.append(newInterval)
        else:
            while i < n and isOverlap(intervals[i], newInterval):
                newInterval = merge(intervals[i], newInterval)
                i += 1
            newList.append(newInterval)
            while i < n:
                newList.append(intervals[i])
                i += 1

        return newList  

