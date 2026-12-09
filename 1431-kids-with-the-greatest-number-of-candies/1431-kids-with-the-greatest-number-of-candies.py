class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        a = max(candies)
        return [c + extraCandies >= a for c in candies]