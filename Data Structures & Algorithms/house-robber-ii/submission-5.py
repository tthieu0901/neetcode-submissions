class Solution:
    def rob(self, nums: List[int]) -> int:
        def rob(start, end):
            memo = [None] * (end - start + 2)
            def backtrack(idx):
                if idx > end:
                    return 0

                if memo[idx] != None:
                    return memo[idx]
                
                memo[idx] = max(backtrack(idx + 1), nums[idx] + backtrack(idx + 2))
                return memo[idx]
            return backtrack(start)

        n = len(nums)
        if n == 1:
            return nums[0]
        return max(rob(0, n - 2), rob(1, n - 1))