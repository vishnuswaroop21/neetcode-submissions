from collections import Counter  
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        if len(s1) > len(s2):
            return False 
        cs1 = Counter(s1)
        cs2 = {}
        for i in s2[:window]:
            if i in s1:
                 cs2[i] = cs2.get(i ,0) +1 
        if cs1 == cs2:
            return True
        print (cs2)
        for i in range(1,len(s2)-window+1):
            print (s2[i+window-1] )
            if s2[i+window-1] in s1:
                 cs2[s2[i+window-1]] = cs2.get(s2[i+window-1] ,0) +1  
            if s2[i-1] in s1:
                cs2[s2[i-1]] -=1 
            if Counter(s1) == Counter(s2[i:i+window]):
                return True

        return False 