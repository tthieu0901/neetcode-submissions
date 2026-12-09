class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n + 1)]
        dp[n] = {0: 1}

        for idx in range(n - 1, -1, -1):
            num = nums[idx]
            for remain in dp[idx + 1]:
                dp[idx][remain + num] += dp[idx + 1][remain]
                dp[idx][remain - num] += dp[idx + 1][remain]

        return dp[0][target]