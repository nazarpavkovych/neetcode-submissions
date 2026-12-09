class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        n = len(hand)//groupSize
        if len(hand)%groupSize:
            return False
        slovnik = dict()
        for i in hand:
            if i in slovnik.keys():
                slovnik[i]+=1
            else:
                slovnik[i] = 1
        while slovnik.keys():
            number = next(iter(slovnik))
            for i in range(groupSize):
                if number not in slovnik:
                    return False
                else:
                    slovnik[number]-=1
                    if slovnik[number]<=0:
                        del slovnik[number]
                    number+=1
        if slovnik.keys():
            return False

        return True

