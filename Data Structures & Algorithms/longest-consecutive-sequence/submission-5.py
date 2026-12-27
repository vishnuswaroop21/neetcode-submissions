class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        nums = list (sorted (set(nums)))
        diff = list ( map( lambda x,y: x - y,[0]+ nums, nums +[0] ) ) [1:-1]
        print(nums,diff)
        maxdiff = 0
        long_diff  = 0
        for delta in diff :
            if delta == -1:
                long_diff +=1 
                maxdiff = max(maxdiff,long_diff)
            else :
                long_diff  = 0

        return maxdiff +1