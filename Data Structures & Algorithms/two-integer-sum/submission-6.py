class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffm ={}
        for i,num in enumerate (nums):
            diff = target - num 
            if diff in diffm:
                return [diffm[diff],i]
            diffm[num]= i



        