class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1] * (n + 1) for _ in range(n + 1)]

        dp[n] = [0] * n
        for idx in range(n - 1, -1, -1):
            for prevIdx in range(-1, idx):
                dp[idx][prevIdx] = dp[idx + 1][prevIdx]
                if prevIdx == -1 or nums[idx] > nums[prevIdx]:
                    dp[idx][prevIdx] = max(dp[idx][prevIdx], 1 + dp[idx + 1][idx])
        return dp[0][-1]