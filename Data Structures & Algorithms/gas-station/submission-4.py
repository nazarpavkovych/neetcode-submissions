class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas)< sum(cost):
            return -1
        start = 0
        nadrz = 0
        i = 0
        while i<len(gas):
            nadrz += gas[i]-cost[i]

            if nadrz <0:
                start = i + 1
                nadrz = 0
            i +=1

        return start
         

            
        


        