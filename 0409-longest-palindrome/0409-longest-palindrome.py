class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = 0
        odd = False

        for i in set(s):
            freq = s.count(i)

            count += (freq // 2) * 2

            if freq % 2 == 1:
                odd = True

        if odd:
            count += 1

        return count