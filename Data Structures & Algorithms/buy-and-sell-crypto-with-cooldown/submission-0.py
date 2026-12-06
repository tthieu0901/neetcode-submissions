class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        
        memo = [[-1] * (n + 1) for _ in range(n)]
        def backtrack(idx, buyIdx):
            if idx >= n:
                return 0
            
            if memo[idx][buyIdx] != -1:
                return memo[idx][buyIdx]

            # skip
            profit = backtrack(idx + 1, buyIdx)

            # buy
            if buyIdx == -1:
                profit = max(profit, backtrack(idx + 1, idx))
            
            # sell
            if buyIdx != -1 and prices[idx] >= prices[buyIdx]:
                profit = max(profit, prices[idx] - prices[buyIdx] + backtrack(idx + 2, -1))

            memo[idx][buyIdx] = profit
            return profit

       
        return backtrack(0, -1)