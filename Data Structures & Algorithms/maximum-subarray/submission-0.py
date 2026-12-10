class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        number = max(nums)
        suma = 0
        i = 0
        while i < len(nums):
            suma += nums[i]
            if suma<=0:
                suma = 0
            else:
                number = max(number,suma)
            i+=1
        return number