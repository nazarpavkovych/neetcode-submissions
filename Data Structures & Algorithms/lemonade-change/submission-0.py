class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five = 0
        ten = 0
        tventy = 0
        for i in bills:
            if i == 10:
                if five <= 0 :
                    return False
                else:
                    five -=1
                ten+=1
            if i == 5:
                five+=1
            if i == 20:
                tventy+=1
                if ten:
                    ten -= 1
                    if five:
                        five -= 1
                    else: return False

                else:
                    if five<3:
                        return False
                    five-=3
        return True
                