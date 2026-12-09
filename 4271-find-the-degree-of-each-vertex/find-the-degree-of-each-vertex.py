class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        n=len(matrix)
        arr=[0]*n
        for i in matrix:
            for j in range(n):
                if i[j]==1:
                    arr[j]+=1
        return arr