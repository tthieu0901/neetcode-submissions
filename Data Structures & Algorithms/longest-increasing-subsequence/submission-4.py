class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * (n + 1)

        for idx in range(n - 1, -1, -1):
            for prevIdx in range(-1, idx):
                dp[prevIdx] = dp[prevIdx]
                if prevIdx == -1 or nums[idx] > nums[prevIdx]:
                    dp[prevIdx] = max(dp[prevIdx], 1 + dp[idx])

        return dp[-1]