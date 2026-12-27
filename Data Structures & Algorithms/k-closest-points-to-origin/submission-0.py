class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        from math import sqrt 
        dis = [ ( sqrt(c[0]**2 + c[1]**2 ), c  )  for c in  points ]
        heapq.heapify(dis)
        op =  []
        for i in range(k):
            op.append(heapq.heappop(dis)[1])

        return op

        