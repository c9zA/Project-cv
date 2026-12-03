class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        freqMap = collections.Counter(s)
        n=len(s)
        ans = []
        hset = set()
        begin = -1
        for i in range(n):
            freqMap[s[i]]-=1
            if freqMap[s[i]]>0:
                hset.add(s[i])
            else:
                hset.discard(s[i])
            if not hset:
                ans.append(i-begin)
                begin=i
        return ans