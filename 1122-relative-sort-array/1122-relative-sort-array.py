class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        l = []

        for i in arr2:
            for j in arr1:
                if i == j:
                    l.append(j)

        for i in sorted(arr1):
            if i not in arr2:
                l.append(i)

        return l