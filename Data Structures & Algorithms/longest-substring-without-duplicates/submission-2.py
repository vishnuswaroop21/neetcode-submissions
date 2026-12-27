class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = {}
        l = 0   
        res = 0 

        for r,val  in enumerate(s):
            if val in mp:
                l = max(l,mp[val]+1)
            mp[val] = r
            res = max(res,r-l+1)
        return res