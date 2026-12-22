class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lefty = [1] * (len(nums)+1)
        righty = [1] * (len(nums)+1)
        output = [1] * len(nums)

        for i in range(len(nums)):
            lefty[i+1] = lefty[i] * nums[i]
        
        for j in range(len(nums)-1,-1,-1):
            righty[j] = righty[j+1] * nums[j]
        
        for i in range(len(nums)):
            output[i] = lefty[i] * righty[i+1]
        return output