class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        list_of_ops = [] 
        for i,v in enumerate(nums):
            if v> 0:
                break 

            if i > 0 and v== nums[i-1]:
                continue
            l = i +1 
            r = len(nums)-1
            while l<r:
                sums = v+nums[l]+nums[r]
                if sums> 0:
                    r -=1
                elif sums  < 0:
                    l+=1
                else:
                    list_of_ops.append([v,nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
                    
                
        return list_of_ops

