class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        ans=[]
        for i in range(len(nums)):
            c=nums[nums[i]]
            ans.append(c)
        return ans 
