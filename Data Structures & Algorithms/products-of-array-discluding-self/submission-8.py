from collections import Counter
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        dic = Counter(nums)
        res =  [0]*len(nums)
        mul  = 1
        if 0 in dic and dic[0] > 1:
            return res
        for j in nums:
            mul *= j if j!=0 else 1
        if 0 in dic and dic[0] == 1:
            i = nums.index(0)

            res[i] = mul
            return res
        return [ mul//i for i in nums ]
        

        