class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        if k > len(nums):
            return []
        return [ max(nums[i:i+k]) for i in range (len(nums) - k+1)]
        