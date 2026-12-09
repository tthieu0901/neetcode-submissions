class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = defaultdict(int)
        dp[0] = 1

        for idx in range(n - 1, -1, -1):
            nextDp = defaultdict(int)
            num = nums[idx]
            for remain in dp:
                nextDp[remain + num] += dp[remain]
                nextDp[remain - num] += dp[remain]
            dp = nextDp

        return dp[target]