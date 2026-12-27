class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        price_len = len(prices) 
        buy = 0 
        sell = 1
        profit = 0
        while buy < price_len and sell < price_len:
            if prices[buy]>prices[sell]:
                buy = sell
            else:
                check =  prices[sell] - prices[buy]
                profit = profit if profit >= check else check 
            sell+=1
        return profit 
                 