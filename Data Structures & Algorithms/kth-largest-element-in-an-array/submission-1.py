class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        from heapq import heapify,heappop
        largest = [ -i for i in nums]
        heapify(largest)
        for i in range(k-1):
            heappop(largest)
        res = heappop(largest)
        return -res if res else 0 