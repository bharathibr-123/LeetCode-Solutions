class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        c=[]
        for i in range(len(nums)):
            d=0
            for j in range(len(nums)):
                if nums[i]>nums[j]:
                    d+=1
            c.append(d)      
        return c