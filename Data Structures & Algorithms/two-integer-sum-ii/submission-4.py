class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0 , len(numbers )-1
        while l<r:
            sm = numbers [l]+ numbers [r]
            if sm == target:
                return [1+l,r+1]

            elif sm < target:
                l+=1
            else:
                r-=1 

        