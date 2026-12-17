class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [[0 for i in range(n)] for j in range(m)]
        if m == 1 or n == 1:
            return 1
        grid[0][1] = 1
        grid[1][0] = 1
        grid[0][0] = 1
        for i in range(0,m):
            for j in range(0,n):
                if i == 0 and j == 0:
                    continue
                hight = 0
                left = 0
                if i - 1 < 0:
                    pass
                else:
                    hight = grid[i-1][j]
                if j -1 < 0:
                    pass
                else:
                    left = grid[i][j-1]
                grid[i][j] = left + hight
        return grid[m-1][n-1]
                

