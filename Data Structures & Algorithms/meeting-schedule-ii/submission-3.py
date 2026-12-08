"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        mp = defaultdict(int)
        minTime = math.inf
        maxTime = 0
        for interval in intervals:
            mp[interval.start] += 1
            mp[interval.end] -= 1
            minTime = min(minTime, interval.start)
            maxTime = max(maxTime, interval.end + 1)
            
        res = 0
        concurrentMeeting = 0
        for i in range(minTime, maxTime + 1):
            concurrentMeeting += mp[i]
            res = max(res, concurrentMeeting)
        
        return res