class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        n = len(nums)

        dp = [False] * (total // 2 + 1) 
        prev = [False] * (total // 2 + 1) 
        dp[0] = prev[0] = True

        for i in range(n - 1, -1, -1):
            for target in range(0, total // 2 + 1):
                if target - nums[i] >= 0:
                    dp[target] = prev[target] or prev[target - nums[i]]
                else:
                    dp[target] = prev[target]

            dp, prev = prev, dp

        return prev[total // 2]


            

            
