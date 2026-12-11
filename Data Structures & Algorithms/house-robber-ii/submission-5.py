class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <=3:
            return max(nums)
        zoz1 = nums[:-1] + [0]
        dp = [None] * len(nums)
        def rek(n):
            if n < 0:
                return 0
            if dp[n] is not None:
                return dp[n]
            var1 = zoz1[n] + rek(n-2)
            var2 = rek(n-1)
            dp[n] = max(var1,var2)
            return dp[n]
        rek(len(nums)-1)
        max1 = dp[len(nums)-1]
        print(zoz1,max1)

        zoz1 = [0] +nums[1:]
        dp = [None] * len(nums)

        rek(len(nums)-1)
 
        return max(max1,dp[len(nums)-1])