class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.dic = {'':[]}
        def dt(seq,stk):
            if len(stk) == 0:
                return
            for _,s in enumerate(stk):
                st2 = stk.copy()
                st2.pop(_)
                seq.append(s)
                key = ''.join(sorted([str(i) for i in seq]))
                self.dic [key] = seq.copy()
                dt(seq,st2)
                seq.pop()
        dt([],nums)
        return list(self.dic.values())

