class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sets = len( set(nums))
        return True if sets != len(nums) else False
        