
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums = sorted(nums,reverse=True)
        ln = len(nums)
        self.lst = []
        self.dic = {}
        #print(nums)
        def back_tr(stk,d):
            if sum(stk) > target:
                return
            rem = target - sum(stk)
            #print(rem,stk)
            for i in range(ln):
                #print('x',d,nums[i])
                if rem >   nums[i]:
                    stk.append(nums[i])
                    back_tr(stk,d+1)
                    stk.pop()
                elif rem ==   nums[i]:
                    stk.append(nums[i])
                    key = ''.join(sorted([ str(i) for i in stk]))
                    #print(key)
                    self.dic[key] = stk.copy()
                    stk.pop() 
        back_tr([],0)
        #print(self.dic)
        return list(self.dic.values())






