from collections import Counter
import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        counts = Counter(nums)
        if 0 in counts.keys() and counts[0] > 1:
            return [0]*len(nums)
        elif  0 in counts.keys() and counts[0] == 1:
            ret_val = [0]*len(nums)
            ret_val[nums.index(0)] = math.prod([ k**v for k,v in counts.items() if k != 0])
            return ret_val
        else:
            product = math.prod([k**v  for k,v in counts.items() if k!=0 ])
            return [ int(product/i) for i in nums ]



            



        