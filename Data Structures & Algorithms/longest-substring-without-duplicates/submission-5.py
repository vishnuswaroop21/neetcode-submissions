class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = {}
        l = 0
        res = 0
        for i,c in enumerate (s):
            if c in mp:
                l = max(mp[c]+1,l)
            mp[c] = i 
            res = max(res,i-l+1)
        return res 