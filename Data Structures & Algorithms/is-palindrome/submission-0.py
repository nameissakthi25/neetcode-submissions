class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1="".join(char.lower() for char in s if char.isalnum())
        left, right=0,len(s1)-1
        while left < right:
            if s1[left]!=s1[right]:
                return False
            left+=1
            right-=1
        return True