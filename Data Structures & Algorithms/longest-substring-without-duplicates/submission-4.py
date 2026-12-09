class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        n = len(s)
        idxMap = {}

        res = 0
        for right in range(n):
            if s[right] in idxMap and left < idxMap[s[right]] + 1:
                left = idxMap[s[right]] + 1
            idxMap[s[right]] = right
            res = max(res, right - left + 1)

        return res
