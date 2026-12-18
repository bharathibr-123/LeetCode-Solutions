class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums=set(nums)
        if len(nums)>=3:
            k=max(nums)
            nums.remove(k)
            j=max(nums)
            nums.remove(j)
            return max(nums)
        return max(nums)

    
    
