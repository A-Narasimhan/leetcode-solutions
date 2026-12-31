class Solution:
    def findCenter(self, A: list[list[int]]) -> int:
        return A[0][A[0][1] in A[1]]