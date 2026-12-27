class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums = sorted(list(set(nums)))
        if len(nums) ==1:
            return 1

        diff = list(map(lambda x,y : x - y,[0]+nums,nums+[0]))[1:-1]
        max_diff = 0
        len_nums = len(diff)
        i = 0
        while (i<len_nums):
            j = i
            maxlen = 0
            while (j<len_nums and diff[j] == -1):
                maxlen+=1
                j+=1
                i+=1
                max_diff = max(maxlen,max_diff)

            i+=1
        return max_diff+1


        