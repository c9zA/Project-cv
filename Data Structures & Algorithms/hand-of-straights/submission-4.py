class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        freqMap = collections.Counter(hand)
        for num in hand:
            if num not in freqMap:
                continue
            start = num
            while start-1 in freqMap:
                start-=1
            while start<=num:
                nextStart = start+groupSize
                for i in range(start, start+groupSize):
                    if i not in freqMap:
                        return False
                    if freqMap[i]==1:
                        del freqMap[i]
                    else:
                        freqMap[i]-=1
                        nextStart = min(nextStart, i)
                start = nextStart
        return True