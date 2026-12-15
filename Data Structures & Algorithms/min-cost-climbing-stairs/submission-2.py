class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = [None] * (len(cost)+1)
        dp[0] = 0
        def rek(k):
            if k<=1:
                return 0
            if dp[k] is not None:
                return dp[k]
            else:
                var1 = cost[k-1] + rek(k-1)
                var2 = cost[k-2] + rek(k-2)
                dp[k] = min(var1,var2)
                return dp[k]
        rek(len(cost))
        return dp[len(cost)]