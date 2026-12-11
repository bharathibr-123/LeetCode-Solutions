class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        

        return sum(1 if  operations[i]=="++X" or operations[i]=="X++" else -1 for i in range(len(operations)) )

            