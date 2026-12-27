class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) ==0:
            return False
        if len(s)==1:
            return True
        s = ''.join([char.lower() for char in s if char.isalnum()])
        if s == s[::-1]:
            return True
        return False
        
        