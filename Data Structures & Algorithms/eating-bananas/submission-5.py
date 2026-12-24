class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        answer = max(piles)
        while left <= right:
            mid = (left+right) // 2 
            addition = 0
            for i in range(len(piles)):
                addition = addition + math.ceil(piles[i]/mid)
            if addition <= h:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1
        
        return answer

