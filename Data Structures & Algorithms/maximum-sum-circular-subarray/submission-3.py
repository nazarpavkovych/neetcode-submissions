class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globMin,globMax = 0,max(nums)
        maxv,minv = 0,0
        count = 0
        for i in range(len(nums)):
            count += nums[i]
            maxv+=nums[i]
            minv+=nums[i]
            globMax = max(globMax,maxv)
            globMin = min(globMin,minv)

            if maxv <= 0:
                maxv = 0
            if minv >=0:
                minv = 0
        if globMax>=0:
            return max(count-globMin,globMax)
        else:
            return globMax


