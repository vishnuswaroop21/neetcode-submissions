class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        from collections import Counter 
        c = Counter (nums)
        if 0 in c:
            if c[0] == 1:
                prod = [ k**v for k,v in c.items() if k != 0]
                p =1 
                for pr in prod:
                    p*=pr
                res = [ 0 for _ in range ( len (nums))]
                res[nums.index(0)]= p
                return res
            else :
                return [ 0 for i in range (len(nums))]
        p =1 
        for n in nums:
            p*= n
        return [ int( p/n) for n in nums]


    


        