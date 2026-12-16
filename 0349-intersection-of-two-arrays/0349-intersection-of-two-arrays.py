class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l=[]
        for i in range(len(nums1)):
            if nums1[i] in nums2 and nums1[i] not in l:
                l.append(nums1[i])
                
        return l
