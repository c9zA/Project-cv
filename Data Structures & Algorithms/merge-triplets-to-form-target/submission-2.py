class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        groups = [False]*6
        for a,b,c in triplets:
            match1 = a==target[0]
            lt1 = a<target[0]
            match2 = b==target[1]
            lt2 = b<target[1]
            match3 = c==target[2]
            lt3 = c<target[2]
            if match1 and match2 and match3:
                return True
            if match1 and not match2 and not match3 and lt2 and lt3:
                groups[0]=True
            elif match2 and not match1 and not match3 and lt1 and lt3:
                groups[1]=True
            elif match3 and not match1 and not match2 and lt1 and lt2:
                groups[2]=True
            elif match2 and match3 and lt1:
                groups[3]=True
            elif match1 and match3 and lt2:
                groups[4]=True
            elif match1 and match2 and lt3:
                groups[5]=True
        if (groups[0] and groups[3]) or (groups[1] and groups[4]) or (groups[2] and groups[5]) or (groups[0] and groups[1] and groups[2]) or (groups[3] and groups[4] and groups[5]) or (groups[3] and groups[4]) or (groups[4] and groups[5]) or (groups[3] and groups[5]):
            return True
        return False