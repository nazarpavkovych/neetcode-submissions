class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def rek(k,buy):
            if k >=len(prices):
                if not buy:
                    return prices[-1]
                return 0
            if (k,buy) in dp.keys():
                return dp[(k,buy)]
            cooldown = rek(k+1,buy)
            if buy:
                price = -prices[k] +rek(k+1, not buy)
                dp[(k,buy)] = max(price,cooldown)
            else:
                sell = prices[k] + rek(k+2, not buy)
                dp[(k,buy)] = max(sell,cooldown)
            return dp[(k,buy)]
        rek(0,True)

        return dp[0,True]




