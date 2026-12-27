class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == '':
            return []
        nums = {
            '2': ['a','b','c']
            ,'3': ['d','e','f']
            ,'4': ['g','h','i']
            ,'5': ['j','k','l']
            ,'6': ['m','n','o']
            ,'7': ['p','q','r','s']
            ,'8': ['t','u','v']
            ,'9': ['w','x','y','z']
        }
        if len(digits) == 1:
            return nums[digits]       
        res = nums[digits[0]].copy()  

        for i in digits[1:]:
            temp = []
            for k in nums[i]:
                for j in res:
                    temp.append(j+k)
            res = temp
        return res 