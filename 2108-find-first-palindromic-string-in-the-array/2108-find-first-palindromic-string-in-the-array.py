class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        for i in range(len(words)):
            s=words[i]
            if s==s[::-1]:
                return s
        else :
            return ""