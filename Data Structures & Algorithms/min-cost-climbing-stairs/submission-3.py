class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)

        cur = 0
        prev = math.inf
        for i in range(n - 1, -1, -1):
            tmp = cur
            cur = cost[i] + min(cur, prev)
            prev = tmp

        return min(cur, prev)