class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        groups = [False]*3
        for a,b,c in triplets:
            match1 = a==target[0]
            le1 = a<=target[0]
            match2 = b==target[1]
            le2 = b<=target[1]
            match3 = c==target[2]
            le3 = c<=target[2]
            if match1 and match2 and match3:
                return True
            if match1 and le2 and le3:
                groups[0]=True
            if match2 and le1 and le3:
                groups[1]=True
            if match3 and le2 and le1:
                groups[2]=True
        return groups[0] and groups[1] and groups[2]