class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        coins.sort()
        from functools import cache
        @cache
        def dfs (i,a):
            if i >= n or a < 0:
                return 0
            if a == 0:
                return 1
            res = 0 
            for j in range(i,n):
                if a-coins[j] >= 0:
                    res += dfs(j,a-coins[j])
            return res
        return dfs(0,amount)
            

        