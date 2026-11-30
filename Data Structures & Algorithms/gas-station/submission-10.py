class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        gasSum, costSum = sum(gas), sum(cost)
        if gasSum<costSum:
            return -1
        n = len(gas)
        l,r = n,n+1
        totalGas = 0
        while r-l<=n:
            if totalGas>=0:
                totalGas+=gas[r%n]-cost[r%n]
                r+=1
            if totalGas<0:
                totalGas+=gas[l%n]-cost[l%n]
                l-=1
        return (l+1)%n