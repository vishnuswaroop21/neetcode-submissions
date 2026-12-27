class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0 
        for i in range (len(s)): 
            for pos in range(2):
                l,r = i,i+pos
                while 0<=l and r < len(s) and s[l] == s[r]:
                    res+=1 
                    l-=1 
                    r+=1
        return res
        