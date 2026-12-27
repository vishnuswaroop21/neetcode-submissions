class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l,r = 0 , m*n -1
        while l<=r:
            k = l+(r-l)//2
            m_k = k//n
            n_k = k%n
            if matrix[m_k][n_k] == target :
                return True 
            elif matrix[m_k][n_k] < target :
                l = k+1
            else:
                r = k -1
        return False 



        