class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [None] * len(nums)
        def rek(n):
            if n<0:
                return 0
            if dp[n] is not None:
                return dp[n]
            var1 = nums[n] + rek(n-2)
            var2 = rek(n-1)
            dp[n] = max(var1,var2)
            return dp[n]
        for i in range(len(nums)-1,-1,-1):
            if dp[i] is None:
                rek(i)
        print(dp)
        return dp[len(nums)-1]