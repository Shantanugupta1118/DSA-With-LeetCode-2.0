class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # def binarySearch(arr, low, high):
        #     while low <= high:
        #         mid = low + (high-low)//2
        #         if arr[mid] == target:
        #             return True
        #         elif arr[mid] < target:
        #             low += 1
        #         else:
        #             high -= 1
        #     return False

        # def findElement(arr):
        #     low, high = 0, len(arr)-1
        #     return binarySearch(arr, low, high)

        # for i in matrix:
        #     if findElement(i):
        #         return True
        # return False

        m, n = len(matrix), len(matrix[0])
        left, right = 0, m*n-1
        while (left <= right):
            mid = left + (right-left)//2
            r = mid//n
            c = mid%n
            val = matrix[r][c]
            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid-1
        return False