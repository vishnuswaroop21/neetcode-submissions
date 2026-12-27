import heapq
from collections import Counter 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        hep_ls = [(-val,i) for i,val in counts.items()]
        heapq.heapify(hep_ls)
        res = []

        for i in range(k):
            res.append(heapq.heappop(hep_ls)[1])
        return res








        