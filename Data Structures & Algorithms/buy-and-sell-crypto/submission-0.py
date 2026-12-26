class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # return maximum profit (no need to track indices)
        profit = 0
        if len(prices) == 1: # if only one day, profit is 0
            return profit
        l = 0
        for r in range(len(prices)):
            if prices[l] < prices[r]: # this window has a profit
                profit = max(profit, (prices[r] - prices[l]))
            else: # prices[l] >= prices[r] meaning 0 or - profit
                l = r
        return profit



        