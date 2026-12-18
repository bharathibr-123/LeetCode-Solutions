class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        k=max(nums)
        nums.remove(k)
        j=max(nums)
        s=(k-1) * (j-1)
        return s