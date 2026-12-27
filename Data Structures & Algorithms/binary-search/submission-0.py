class Solution:
    def search(self, nums: List[int], target: int) -> int:

        low,hig = 0,len(nums) -1
        
        while(low <= hig):
            key = low +((hig-low)//2)

            if nums[key] == target:
                return key
            elif nums[key] < target:
                low = key + 1
            else:
                hig = key - 1
        return -1
            
        