class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) ==0:
            return False
        if len(s)==1:
            return True
        s = [char.lower() for char in s if char.isalnum()]
       # print(s)
        le = int(len(s)/2)
        i = 0 
        while i < le:
            if s[i]!= s[-i-1]:
                return False
            i+=1
        return True
        