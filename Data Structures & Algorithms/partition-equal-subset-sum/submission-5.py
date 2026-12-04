class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        n = len(nums)

        dp = [[False] * (total // 2 + 1) for _ in range(n + 1)]
        for i in range(n + 1): dp[i][0] = True

        for i in range(n - 1, -1, -1):
            for target in range(0, total // 2 + 1):
                if target - nums[i] >= 0:
                    dp[i][target] = dp[i + 1][target] or dp[i + 1][target - nums[i]]
                else:
                    dp[i][target] = dp[i + 1][target]
                    
        return dp[0][total // 2]


            

            
