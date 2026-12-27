class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        from functools import cache
        coins.sort()
        @cache
        def dfs (i: int,a : int):

            if a == 0:
                return 1
            if i >= len(coins):
                return 0 
            res = 0
            if a >= coins[i]:
                res = dfs(i+1,a)
                res += dfs(i,a-coins[i])
            return res

        return dfs(0,amount)

            

        