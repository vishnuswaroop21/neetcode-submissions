class Solution:
    def rob(self, nums: List[int]) -> int:
        roba=robb = 0
        for num in nums:
            temp = max(num+roba,robb)
            roba= robb
            robb = temp

        return robb
