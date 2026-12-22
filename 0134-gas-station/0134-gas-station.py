class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        d = sum(gas)
        g = sum(cost)

        if g > d:
            return -1

        s = 0
        start = 0

        for i in range(len(gas)):
            s += gas[i] - cost[i]

            if s < 0:
                start = i + 1
                s = 0

        return start