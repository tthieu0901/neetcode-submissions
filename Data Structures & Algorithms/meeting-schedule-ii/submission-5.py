"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])

        res = 0
        concurrentMeeting = 0

        s = e = 0
        n = len(intervals)
        while s < n:
            if start[s] < end[e]:
                concurrentMeeting += 1
                s += 1
            else:
                concurrentMeeting -= 1
                e += 1
            res = max(res, concurrentMeeting)
        
        return res