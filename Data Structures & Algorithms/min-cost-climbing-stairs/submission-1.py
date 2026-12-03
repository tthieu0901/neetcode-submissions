class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)

        memo = [-1] * n
        def backtrack(idx):
            if idx == n:
                return 0
            
            if idx > n:
                return math.inf

            if memo[idx] != -1:
                return memo[idx]

            memo[idx] = cost[idx] + min(backtrack(idx + 1), backtrack(idx + 2))
            return memo[idx] 

        return min(backtrack(0), backtrack(1))