class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        stack = []
        minv,maxv = 0,0
        i = 0
        while i < len(intervals):
            while i<len(intervals) and  stack and (stack[-1][0]>=intervals[i][0] or stack [-1][1] >=intervals[i][0]) :
                inter = stack.pop()
                inter[0] = min(inter[0],intervals[i][0])
                inter[1] = max(inter[1],intervals[i][1])
                stack.append(inter)
                i+=1
            if i<len(intervals):
                stack.append(intervals[i])
            i+=1
        return stack

