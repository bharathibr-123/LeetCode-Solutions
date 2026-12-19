class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        even = [x for x in nums if x % 2 == 0]
        odd = [x for x in nums if x % 2 != 0]

        return [x for pair in zip(even, odd) for x in pair]