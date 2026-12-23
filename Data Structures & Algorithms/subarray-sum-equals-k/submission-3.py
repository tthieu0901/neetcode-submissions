class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # prefixSum[i -> j] = prefixSum[j + 1] - prefixSum[i] = k
    
        prefixSum = defaultdict(int)
        prevSum = 0

        res = 0
        for num in nums:
            prefixSum[prevSum] += 1
            prevSum += num
            res += prefixSum[prevSum - k]
        
        return res

        

