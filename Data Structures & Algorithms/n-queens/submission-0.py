class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        if n == 0 :
            return []
        res = [] 
        boad = [ ['.' for i in range(n)] for j in range(n)]
        print (boad)
        def checker(n,d,i):
            if d == 0 : 
                return True 
            of = 1
            for j in range (d-1,-1,-1):
                if boad[j][i] == 'Q':
                    return False 
                elif    i-of >=0 and  boad[j][i-of] == 'Q':
                    return False 
                elif     i+of <n  and  boad[j][i+of] == 'Q':
                    return False 
                of+=1
            return True 

        def nqueens(n,d):
            if d ==n : 
                return 
            for i in range(n):
                if checker(n,d,i) :

                    boad[d][i] = 'Q'

                    if  n - 1 == d :
                        res.append(  [ ''.join(j) for j in boad ])
                        pass
                    else: 
                        nqueens(n,d+1)
                    boad[d][i] = '.'


        nqueens(n,0)
        return res 
                        
                
