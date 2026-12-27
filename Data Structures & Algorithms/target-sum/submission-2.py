class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {
            0:1
        }
        for i in nums:
            n_dp = {}
            for k,v in dp.items():
                n_dp[k-i] = n_dp.get(k-i,0)+ v
                n_dp[k+i] = n_dp.get(k+i,0)+ v
            dp = n_dp
        return dp.get(target,0)