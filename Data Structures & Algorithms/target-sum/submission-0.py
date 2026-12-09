class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = [{} for _ in range(n)]
        def backtrack(idx, remain):
            if idx == n:
                return 1 if remain == 0 else 0
            
            if remain in memo[idx]:
                return memo[idx][remain]

            num = nums[idx]
            memo[idx][remain] = backtrack(idx + 1, remain - num) + backtrack(idx + 1, remain + num)
            return memo[idx][remain]

        return backtrack(0, target)