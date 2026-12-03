class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        freqMap = collections.Counter(s)
        n=len(s)
        begin = 0
        ans = []
        while begin<n:
            if freqMap[s[begin]]==1:
                ans.append(1)
                begin+=1
                continue
            hset = set(s[begin])
            freqMap[s[begin]]-=1
            idx=begin+1
            while hset and idx<n:
                if s[idx] not in hset and freqMap[s[idx]]>1:
                    hset.add(s[idx])
                freqMap[s[idx]]-=1
                if freqMap[s[idx]]==0:
                    hset.discard(s[idx])
                idx+=1
            ans.append(idx-begin)
            begin=idx
        return ans