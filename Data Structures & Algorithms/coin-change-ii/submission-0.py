class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}
        def rek(k,amount):
            if k >=len(coins):
                return 0
            if (k,amount) in dp.keys():
                return dp[(k,amount)]
            if amount == 0:
                return 1
            if amount<0:
                return 0
            dp[(k,amount)] = rek(k,amount-coins[k]) + rek(k+1,amount)
            return dp[(k,amount)]
        return rek(0,amount)
        