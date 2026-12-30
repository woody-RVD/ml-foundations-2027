# 121. Best Time to Buy and Sell Stock (Easy) - https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Solution 1: one pass, keep the lowest price so far and check the profit if sold today, O(n) time, O(1) space

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy_Point = prices[0] 
        profit = 0

        for i in range(len(prices)):
            if prices[i] < buy_Point:
                buy_Point = prices[i]
            if prices[i] - buy_Point > profit:
                profit = prices[i] - buy_Point
        return profit
