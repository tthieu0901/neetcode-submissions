class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        n = len(nums)

        memo = [dict() for _ in range(n)]
        def backtrack(idx, target):
            if target == 0:
                return True

            if idx == n:
                return False

            if target in memo[idx]:
                return memo[idx][target]

            memo[idx][target] = backtrack(idx + 1, target) or backtrack(idx + 1, target - nums[idx])
            return memo[idx][target]

        
        return backtrack(0, total // 2)


            

            
