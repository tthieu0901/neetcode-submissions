class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        
        memo = [{} for _ in range(n)]
        def backtrack(idx, buying):
            if idx >= n:
                return 0
            
            if buying in memo[idx]:
                return memo[idx][buying]

            skip = backtrack(idx + 1, buying)
            if buying:
                memo[idx][buying] = max(skip, backtrack(idx + 1, False) - prices[idx])
            else:
                memo[idx][buying] = max(skip, backtrack(idx + 2, True) + prices[idx])

            return memo[idx][buying]

       
        return backtrack(0, True)