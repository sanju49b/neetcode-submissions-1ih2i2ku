class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            want = target - nums[i]
            if want in hashmap:
                return [hashmap[want],i]
            else:
                hashmap[nums[i]] = i