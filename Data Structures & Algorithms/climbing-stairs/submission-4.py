class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        curent,nex = 1,2
        i = 2
        while i < n:
           curent,nex = nex , curent+nex
           i+=1
        return nex
        