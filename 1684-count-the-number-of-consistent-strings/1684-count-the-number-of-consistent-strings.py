class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        return sum(all( j in allowed for j in i)for i in words )