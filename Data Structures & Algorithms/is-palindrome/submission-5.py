class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 0:
            return False 
        if len(s) == 1:
            return True 
        string  = [ l.lower()  for l in s if l.isalnum()]
        return True if string == string [::-1] else False 