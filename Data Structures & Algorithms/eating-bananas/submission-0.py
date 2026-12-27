import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k,max_k =1,max(piles)
        cal_k_min = max(piles)
    
        while min_k<=max_k:
            mid_k =  (min_k +max_k )//2
            cal_h = sum([math.ceil (float(i)/mid_k) for i in piles])
            if cal_h <= h:
                cal_k_min = mid_k
                max_k = mid_k -1
            else :
                min_k = mid_k+1

        return cal_k_min
        