class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        memo = [None] * n
        def backtrack(idx):
            if idx == n:
                return True

            if memo[idx] != None:
                return memo[idx]

            word = ""
            for i in range(idx, n):
                word += s[i]
                if word in wordDict and backtrack(i + 1):
                    return True

            memo[idx] = False
            return memo[idx]
        
        return backtrack(0)

            