class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        minv = newInterval[0]
        maxv = newInterval[1]
        zoznam = []
        final = None
        for i in range(len(intervals)):
            if intervals[i][0] > newInterval[1] :
                zoznam.append([minv,maxv])
                final = i
                break


            if intervals[i][1] < newInterval[0] or intervals[i][0] > newInterval[1]:
                zoznam.append(intervals[i])
            else:
                minv = min(minv,intervals[i][0])
                maxv = max(maxv,intervals[i][1])
            if intervals[i][0] >= newInterval[0]:
                minv = min(minv,intervals[i][0])
        else:
            zoznam.append([minv,maxv])
        if final is not None:
            for i in range(final,len(intervals)):
                zoznam.append(intervals[i])
        return zoznam
                
        