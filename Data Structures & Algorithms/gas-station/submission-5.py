class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        gasSum, costSum = sum(gas), sum(cost)
        if gasSum<costSum:
            return -1
        n = len(gas)
        l,r = n,n
        totalGas = gas[0]-cost[0]
        while r-l<n-1:
            while totalGas>=0 and r-l<n-1:
                r+=1
                totalGas+=gas[r%n]-cost[r%n]
            while totalGas<0 and r-l<n-1:
                l-=1
                totalGas+=gas[l%n]-cost[l%n]
        return l%n