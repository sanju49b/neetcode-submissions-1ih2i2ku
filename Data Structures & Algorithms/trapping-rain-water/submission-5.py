class Solution:
    def trap(self, height: List[int]) -> int:
        leftmax = [0] * (len(height)+1)
        rightmax = [0] * (len(height)+1)
        for i in range(len(height)):
            leftmax[i+1] = max(leftmax[i],height[i])
        for i in range(len(height)-1,-1,-1):
            rightmax[i] = max(rightmax[i+1],height[i])
        sums = 0
        for i in range(len(height)):
            addition = min(leftmax[i],rightmax[i]) - height[i]
            if addition > 0:
                sums = sums + addition
        return sums
