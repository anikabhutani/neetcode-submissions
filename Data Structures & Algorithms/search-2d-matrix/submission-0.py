class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #find row by binary searching to find col to search <= target < next col
        col1 = [row[0] for row in matrix]
        left = 0
        right = len(col1) - 1
        currcol = -1
        while left <= right:
            middle = left + ((right - left) // 2)
            if col1[middle] > target:
                right = middle - 1
            elif col1[middle] <= target:
                currcol = middle
                left = middle + 1
            else:
                right = middle - 1

        if currcol == -1:
            return False

        #binary search within row
        
        left = 0
        right = len(matrix[currcol]) - 1
        while left <= right:
            middle = left + ((right - left) // 2)
            if matrix[currcol][middle] > target:
                right = middle - 1
            elif matrix[currcol][middle] == target:
                return True
            else:
                left = middle + 1
        return False