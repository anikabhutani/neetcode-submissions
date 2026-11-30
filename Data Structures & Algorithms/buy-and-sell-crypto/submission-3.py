class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr_min = prices[0]
        profit = 0
        for p in prices:
            profit = max(profit, p - curr_min)
            curr_min = min(p, curr_min)

        return profit
