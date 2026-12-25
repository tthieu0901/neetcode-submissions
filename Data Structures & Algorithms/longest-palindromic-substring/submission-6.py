class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        maxLen = 0
        start = 0

        def expand(left, right):
            nonlocal maxLen, start
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            curLen = (right - 1 - (left + 1)) +1 
            if curLen > maxLen:
                maxLen = curLen
                start = left + 1

        for i in range(n):
            expand(i, i)
            expand(i, i + 1)

        return s[start:start + maxLen]


