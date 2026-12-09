
class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        zoznam = []
        for i in range(len(triplets)):
            if triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                continue
            zoznam.append(triplets[i])
        prvy = False
        druhy = False
        treti = False
        
        for trip in zoznam:
            if trip[0] == target[0]:
                prvy = True
            if trip[1] == target[1]:
                druhy = True
            if trip[2] == target[2]:
                treti = True
        if prvy and druhy and treti :
            return True
        return False

            