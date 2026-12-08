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
        for interval in intervals:
            mp[interval.start] += 1
            mp[interval.end] -= 1
            
        res = 0
        concurrentMeeting = 0
        for i in sorted(mp.keys()):
            concurrentMeeting += mp[i]
            res = max(res, concurrentMeeting)
        
        return res