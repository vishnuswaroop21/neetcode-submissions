class Solution:
    def climbStairs(self, n: int) -> int:
        step0,step1 = 0,1 

        for i in range (n):
            temp = step1
            step1 +=step0
            step0 = temp
        return step1
        