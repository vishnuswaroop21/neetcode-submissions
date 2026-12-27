class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [{} for i in range(9)]
        cols = [{} for i in range(9)]
        boxs = [{} for i in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j]!='.':
                    boxval = int(j/3) + 3* int (i/3) 
                    intval = int(board[i][j])
                   # print (i,j,boxval,intval) 
                   
                    if intval not in rows[i].keys() and intval not in cols[j].keys() and intval not in boxs[boxval].keys():
                        boxs[boxval][intval] = 1
                        cols[j][intval] = 1
                        rows[i][intval] = 1
                    else: 
                        return False  
                    #print (rows,cols,boxs) 
        return True                                


        