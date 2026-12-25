class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numIdxMap = {}

        for i, num in enumerate(nums):
            if target - num in numIdxMap:
                return [numIdxMap[target - num], i]
            numIdxMap[num] = i
        return -1