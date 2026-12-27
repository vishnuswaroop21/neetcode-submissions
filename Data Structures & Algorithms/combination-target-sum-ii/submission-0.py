class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates,reverse = True)
        self.dic = {}
        ln = len(candidates)

        def bt(stk,d):
            if len(d) == 0 or sum(stk) > target:
                return 
            rem = target - sum(stk) 
           
            for _,i in enumerate(d):
                if rem > i:
                    stk.append(i)
                    bt(stk,d[_+1::])
                    stk.pop()
                elif  rem == i:
                    stk.append(i)
                    key = ''.join(sorted([str(i) for i in stk]))
                    print(d)
                    self.dic[key] = stk.copy()
                    stk.pop()                
        bt([],candidates.copy())
        return list(self.dic.values())
        