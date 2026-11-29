class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [[-1] * (n + 1) for _ in range(n)]
        def backtrack(idx, prevIdx):
            if idx == n:
                return 0

            if memo[idx][prevIdx] != -1:
                return memo[idx][prevIdx] 
            
            res = backtrack(idx + 1, prevIdx)
            if prevIdx == -1 or nums[idx] > nums[prevIdx]:
                res = max(res, 1 + backtrack(idx + 1, idx))
            
            memo[idx][prevIdx] = res
            return memo[idx][prevIdx]

        return backtrack(0, -1)