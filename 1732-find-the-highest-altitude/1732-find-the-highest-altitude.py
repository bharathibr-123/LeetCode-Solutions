class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        l=[0,]
        c=0
        for i in range(len(gain)):
            c+=gain[i]
            l.append(c)
        return max(l)
