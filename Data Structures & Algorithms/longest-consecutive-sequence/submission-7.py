class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        st = list(sorted(set(nums)))
        res = list(map(lambda x: x[0]-x[1],zip([0]+st,st+[0])))[1:-1]
        maxdiff =  0 
        long_diff = 0
        in_flag = 0
        for i in res:
            if i == -1:
                in_flag = 1
                long_diff+=1 
                maxdiff = max(maxdiff,long_diff)
            else:
                long_diff = 0
        return maxdiff+1 
        