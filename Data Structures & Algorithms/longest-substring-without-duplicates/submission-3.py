class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = {}
        l = 0   
        res = 0 

        for r,val  in enumerate(s):
            l = max(l,mp[val]+1)if val in mp else l
            mp[val] = r
            res = max(res,r-l+1)
        return res