class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        from heapq import heapify,heappop,heappush
        stones = [-i for i in stones]
        heapify(stones)

        while len(stones) > 1:
            a  =  heappop(stones)
            b  =  heappop(stones)
            res =  -abs(a-b)
            print(a,b,res)
            if res and (a):
                heappush(stones,res)
        return -stones[0] if stones else 0
            

        


        
        