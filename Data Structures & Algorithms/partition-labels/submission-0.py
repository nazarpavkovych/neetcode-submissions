class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        slovnik = {}
        slov = {}

        for i in s:
            slovnik[i] = 1 + slovnik.get(i,0)
        l,r = -1,0
        zoznam = []
        while l<len(s) and r<len(s):
            slov[s[r]] = 1 + slov.get(s[r],0)
            bolo = True
            for i in slov.keys():

                if slov[i]<slovnik[i]:
                    bolo = False
            if bolo:
                zoznam.append(r-l)
                slov = {}
                l = r
            r += 1
        return zoznam
            
