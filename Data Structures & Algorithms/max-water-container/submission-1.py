class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1

        res = 0
        while left < right:
            if heights[left] > heights[right]:
                res = max(res, heights[right] * (right - left))
                right -= 1
            else:
                res = max(res, heights[left] * (right - left))
                left += 1

        return res