class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        self.dic = {}
        
        def bt(seq,stk):
            if len(stk) == 0:
                return
            if len(stk) == 1:
                seq.append(stk.pop())
                key = ''.join([str(i) for i in seq])
                self.dic[key] = seq.copy()
                seq.pop()
                return
            
            for p,i in enumerate(stk):
                st2 = stk.copy()
                x  = st2.pop(p)
                seq.append(i)
                bt(seq,st2)
                seq.pop()
        bt([],nums.copy())
        return list( self.dic.values())






