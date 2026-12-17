class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        suma = sum(nums)
        prefix = [nums[0]]
        if suma%2:
            return False
        
        suma=suma//2
        dp = [False] * (len(nums)*suma+1)
        temp = 0
        dp[0] = True

        for i in range(len(nums)):
            x = nums[i]
            for k in range(suma,-1,-1):
                if dp[k-x]:
                    dp[k] = True

        return dp[suma]

            
            
            
