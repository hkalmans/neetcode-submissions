class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0 
        maxp = 0

        for right in range(left, len(prices)):
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                maxp = max(maxp, profit)
            else:
                left = right
        return maxp