from collections import defaultdict 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            lp = [0]*26
            for c in s:
                lp[ord(c) - ord('a')]+=1
            dic [tuple(lp)].append(s)
        return list(dic.values())