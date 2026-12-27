class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {0: 1}
        for num in nums:
            next_dp = {}
            for s, count in dp.items():
                for op in [1, -1]:
                    new_sum = s + op * num
                    next_dp[new_sum] = next_dp.get(new_sum, 0) + count
            dp = next_dp
        return dp.get(target, 0)