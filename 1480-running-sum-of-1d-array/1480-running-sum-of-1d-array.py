class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        b=[]
        c=0
        for num in nums:
            c+=num
            b.append(c)

        return b

