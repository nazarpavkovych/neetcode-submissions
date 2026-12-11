class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        curent,nex = 1,2
        for i in range(2,n):
           curent,nex = nex , curent+nex
        return nex
        