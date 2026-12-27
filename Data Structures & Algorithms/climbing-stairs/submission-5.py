class Solution:
    def climbStairs(self, n: int) -> int:
        cu,pr = 1,1
        for i in range (n):
            temp = cu
            cu += pr
            pr = temp
        return pr
