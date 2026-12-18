class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        k = []
        m = []

        for i in nums1:
            if i not in nums2:
                k.append(i)

        for i in nums2:
            if i not in nums1:
                m.append(i)

        return [list(set(k)), list(set(m))]