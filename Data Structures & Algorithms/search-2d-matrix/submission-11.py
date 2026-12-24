class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)#rows
        n = len(matrix[0]) # columns
        left = 0
        right = m - 1
        while left <= right:
            mid = (left+right) // 2
            if matrix[mid][0] > target:
                right = mid - 1
            elif matrix[mid][n-1] < target:
                left = mid + 1
            else:
                left = 0
                right = n - 1
                while left <= right:
                    middle = (left+right) // 2
                    if matrix[mid][middle] == target:
                        return True
                    elif matrix[mid][middle] > target:
                        right = middle - 1
                    else:
                        left = middle + 1
        return False

        