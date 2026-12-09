class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n1 = len(word1)
        n2 = len(word2)

        memo = [[-1] * n2 for _ in range(n1)]
        def backtrack(idx1, idx2):
            if idx1 == n1:
                return n2 - idx2
            if idx2 == n2:
                return n1- idx1
        
            if memo[idx1][idx2] != -1:
                return memo[idx1][idx2]

            w1 = word1[idx1] 
            w2 = word2[idx2]
            if w1 == w2:
                memo[idx1][idx2] = backtrack(idx1 + 1, idx2 + 1)
            else:
                replace = backtrack(idx1 + 1, idx2 + 1)
                delete1 = backtrack(idx1 + 1, idx2)
                delete2 = backtrack(idx1, idx2 + 1)
                memo[idx1][idx2] = 1 + min(replace, delete1, delete2)
            return memo[idx1][idx2]
            

        return backtrack(0, 0)