class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        loc_max = nums[0]
        loc_min = nums[0]
        global_max = nums[0]

        for x in nums[1:]:
            prev_max = loc_max

            loc_max = max(x, prev_max * x, loc_min * x)
            loc_min = min(x, prev_max * x, loc_min * x)

            if loc_max > global_max:
                global_max = loc_max

        return global_max


        
