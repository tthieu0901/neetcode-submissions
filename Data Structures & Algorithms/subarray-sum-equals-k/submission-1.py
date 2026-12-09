class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefixSum = [0] * (n + 1)
        
        prefixMap = defaultdict(list)
        for i in range(n):
            prefixSum[i + 1] = prefixSum[i] + nums[i]

        cnt = 0
        for i in range(n, -1 , -1):
            cnt += len(prefixMap[prefixSum[i] + k])
            prefixMap[prefixSum[i]].append(i)

        return cnt