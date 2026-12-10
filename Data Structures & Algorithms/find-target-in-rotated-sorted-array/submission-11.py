class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binarySearch(l, r, target):
            while l <= r:
                m = l + (r - l) // 2
                if nums[m] == target:
                    return m
                if nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1

            return -1

        left = 0
        right = len(nums) - 1

        while left <= right:
            if nums[left] <= nums[right]:
                return binarySearch(left, right, target)

            mid = left + (right - left) // 2
            if nums[left] <= nums[mid]: # left to mid sorted
                if nums[left] <= target <= nums[mid]:
                    return binarySearch(left, mid, target)
                else:
                    left = mid + 1
            else:
                if nums[mid] <= nums[right]:
                    if nums[mid] <= target <= nums[right]:
                        return binarySearch(mid, right, target)
                    else:
                        right = mid - 1
                else:
                    right = mid - 1

        return -1
