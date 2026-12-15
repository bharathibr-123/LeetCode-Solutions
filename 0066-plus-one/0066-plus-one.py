class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        a = int(''.join(map(str, digits)))
        a += 1
        return list(map(int, str(a)))