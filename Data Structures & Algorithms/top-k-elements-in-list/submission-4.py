class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from heapq import heapify,heappop
        from collections import Counter
        ls = Counter ( nums)
        heap = [ (-v,k) for k,v in ls.items()]
        heapify(heap)
        print (heap)
        res =[]
        for i in range (k):
            res.append(heappop(heap)[1])
        return res