class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2, n3 = len(s1), len(s2), len(s3)
        if n3 != n1 + n2:
            return False

        memo = [[None] * (n2 + 1) for _ in range(n1 + 1)]
        def backtrack(i, j):
            if i == n1 and j == n2:
                return True

            if memo[i][j] != None:
                return memo[i][j]
                
            k = i + j
            if i < n1 and s3[k] == s1[i] and backtrack(i + 1, j):
                return True
            
            if j < n2 and s3[k] == s2[j] and backtrack(i, j + 1):
                return True

            memo[i][j] = False
            return memo[i][j]

        return backtrack(0, 0)

        