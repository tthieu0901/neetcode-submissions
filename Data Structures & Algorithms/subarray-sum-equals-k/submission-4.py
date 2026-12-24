class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = defaultdict(int)
        cur_prefix = 0

        cnt = 0
        for num in nums:
            prefix_sum[cur_prefix] += 1
            cur_prefix += num
            cnt += prefix_sum[cur_prefix - k]
        
        return cnt


