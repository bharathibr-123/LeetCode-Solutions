class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        b = []
        for i in range(len(accounts)):
            c = 0
            for j in accounts[i]:
                c += j
            b.append(c)
        return max(b)
        
