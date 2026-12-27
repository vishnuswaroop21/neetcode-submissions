class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pos = {}
        for k,v in enumerate(nums):
            diff = target - v
            if diff in pos:
                return [pos[diff],k]
            pos[v] = k
        return  