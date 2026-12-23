class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        prev = 0
        cur = 0

        for i in range(n - 1, -1, -1):
            tmp = cur
            cur = max(
                nums[i] + prev,
                cur
            )
            prev = tmp
        return cur
            
