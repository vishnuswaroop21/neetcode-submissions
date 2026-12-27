class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sts ={}
        for st in strs:
            t= ''.join(sorted(st))
            if t not in sts:
                sts[t] = [st]
            else:
                sts[t]. append (st)
        return [ v for v in sts.values()]

        