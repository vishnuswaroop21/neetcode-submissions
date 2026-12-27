class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0 for i in range(9)]
        cols = [0 for i in range(9)]
        boxs = [0 for i in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j]!='.':
                    boxval = int(j/3) + 3* int (i/3) 
                    intval = int(board[i][j])
                   # print (i,j,boxval,intval) 
                   
                    if  not (1<<intval & rows[i] ) and  not( 1<<intval & cols[j]  ) and  not(1<<intval & boxs[boxval] ) :
                        boxs[boxval]    |= 1<<intval 
                        cols[j]         |= 1<<intval 
                        rows[i]         |= 1<<intval 
                    else: 
                        return False  
                    #print (rows,cols,boxs) 
        return True                                


        