class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        
        num=[]
        for i in range(len(nums)):
            nu=nums[i]**2
            num.append(nu)

        return sorted(num)