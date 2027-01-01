class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        s = ""

        while columnNumber > 0:
            columnNumber -= 1

            r = columnNumber % 26
            s = chr(r + 65) + s

            columnNumber //= 26

        return s