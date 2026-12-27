class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m,n = len(matrix) ,len(matrix[0])
        print(m,n)
        l,r = 0 , m*n-1

        while l <= r  :
            key = l+ ((r-l)//2)
            x_key = key//n
            y_key = key%n

            if matrix[x_key][y_key] == target:
                return True 
            elif  matrix[x_key][y_key] < target:
                l = key + 1
            else:
                r = key - 1

        return False
        