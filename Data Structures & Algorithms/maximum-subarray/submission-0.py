class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        found = False
        for num in nums:
            if num > 0:
                found = True
        
        if found == False:
            return max(nums)

        maxSum = 0
        curSum = 0
        for num in nums:
            curSum = max(curSum + num, 0)
            maxSum = max(curSum, maxSum)

        return maxSum