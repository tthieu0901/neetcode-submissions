class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
    
        dp = [0] * (n2 + 1)
        
        for i in range(n1 - 1, -1, -1):
            nextRow = [0] * (n2 + 1)
            for j in range(n2 - 1, -1, -1):
                if text1[i] == text2[j]:
                    nextRow[j] = 1 + dp[j + 1]
                else:
                    nextRow[j] = max(dp[j], nextRow[j + 1])
                
            dp, nextRow = nextRow, dp

        return dp[0]