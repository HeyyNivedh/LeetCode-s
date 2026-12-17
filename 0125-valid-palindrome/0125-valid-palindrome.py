class Solution:
    def isPalindrome(self, s: str) -> bool:
        left=0
        clean="".join(char.lower() for char in s if char.isalnum())
        right=len(clean)-1
        while left<right:
            if clean[left]!=clean[right]:
                 return False
            left+=1
            right-=1
        return True
        