from collections import Counter  
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        if len(s1) > len(s2):
            return False 
        for i in range(len(s2)-window+1):
            print(s2[i:i+window],':',Counter(s1) , Counter(s2[i:i+window]))
            if Counter(s1) == Counter(s2[i:i+window]):
                return True
        return False 