class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        print(len(nums) ,len(list(set(nums))))
        return False if len(nums) == len(list(set(nums))) else True
         