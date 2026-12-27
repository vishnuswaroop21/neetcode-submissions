class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2 == 1:
            return False 
        total = sum(nums)
        target= total//2 
        dp = 1<<0
        for num in nums:
            dp |= dp<< num
        return (dp & (1<< target)) !=0


        
        