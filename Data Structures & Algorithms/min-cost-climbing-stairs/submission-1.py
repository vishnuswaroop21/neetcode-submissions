class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # select the cost of last 2 setps and add the 
        for i in range (len(cost)-3,-1,-1):
            cost[i] += min(cost[i+1],cost[i+2])
        return min(cost[0],cost[1])