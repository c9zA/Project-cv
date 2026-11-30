class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freqMap = collections.Counter(hand)
        uniqueHeap = list(freqMap.keys())
        heapq.heapify(uniqueHeap)
        groups = len(hand)//groupSize
        if groups*groupSize!=len(hand):
            return False
        while groups>0:
            tempSize = 0
            if not uniqueHeap:
                return False
            start = uniqueHeap[0]
            addBack = []
            while tempSize<groupSize:
                cur = start+tempSize
                if cur not in freqMap:
                    return False
                # if not uniqueHeap:
                #     return False
                heapq.heappop(uniqueHeap)
                if freqMap[cur]==1:
                    del freqMap[cur]
                else:
                    freqMap[cur]-=1
                    addBack.append(cur)
                tempSize+=1
            for ele in addBack:
                heapq.heappush(uniqueHeap, ele)
            groups-=1
        return True