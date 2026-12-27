from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = Counter(nums)
        lst = [ (-j,i) for i,j in vals.items() ]
        heapq.heapify(lst)
        print(lst)
        res = []
        for i in range (k):
            res.append(heapq.heappop(lst)[1])
        return res





        