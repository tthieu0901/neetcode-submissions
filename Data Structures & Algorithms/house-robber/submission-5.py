class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [None] * n
        def backtrack(idx):
            if idx >= n:
                return 0

            if memo[idx] != None:
                return memo[idx]

            memo[idx] = max(nums[idx] + backtrack(idx + 2), backtrack(idx + 1))
            return memo[idx]

        return backtrack(0)
            
