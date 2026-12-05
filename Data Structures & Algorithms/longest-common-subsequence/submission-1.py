class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
    
        memo = [[-1] * n2 for  _ in range(n1)]
        def backtrack(idx1, idx2):
            if idx1 == n1 or idx2 == n2:
                return 0

            if memo[idx1][idx2] != -1:
                return memo[idx1][idx2]
            
            if text1[idx1] == text2[idx2]:
                memo[idx1][idx2] = 1 + backtrack(idx1 + 1, idx2 + 1)
            else:
                memo[idx1][idx2] = max(backtrack(idx1 + 1, idx2), backtrack(idx1, idx2 + 1))

            return memo[idx1][idx2]

        return backtrack(0, 0)