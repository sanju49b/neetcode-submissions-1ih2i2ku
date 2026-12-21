class Solution:
    def Palindrome(self,s):
        left = 0
        right = len(s) - 1
        while left <= right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return False
        return True
        
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left <= right:
            if s[left] != s[right]:
                skipL,skipR = s[left+1:right+1],s[left:right]
                return self.Palindrome(skipL) or self.Palindrome(skipR)
            left,right = left+1,right-1
        return True        

        