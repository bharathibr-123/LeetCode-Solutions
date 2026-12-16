class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #return list(set(nums1) & set(nums2)) 
        result = []

        for num in nums1:
            if num in nums2:
                # What should you do here?
                result.append(num)
                nums2.remove(num)

        return result