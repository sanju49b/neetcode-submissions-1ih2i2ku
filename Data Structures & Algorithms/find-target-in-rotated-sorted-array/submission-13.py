class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            middle = (left+right) // 2
            if nums[middle] == target:
                return middle
            
            # right half is sorted
            if nums[middle] <= nums[right]:
                if nums[middle] <= target <= nums[right]:
                    left = middle + 1
                else:
                    right = middle - 1
            # left half is sorted
            else:
                if target > nums[middle] or target < nums[left]:
                    left = middle + 1
                else:
                    right = middle -1
        return -1
