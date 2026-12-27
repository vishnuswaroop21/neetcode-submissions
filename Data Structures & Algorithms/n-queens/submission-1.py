class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        if n == 0:
            return []

        self.res = []
        boad = [[0 for _ in range(n)] for _ in range(n)]

        if_case = lambda x: 'Q' if x == -1 else '.'

        def mask(n, d, i):
            of = 1
            for x in range(d+1, n):
                boad[x][i] += 1
                if i + of < n:
                    boad[x][i + of] += 1
                if i - of >= 0:
                    boad[x][i - of] += 1
                of += 1

        def demask(n, d, i):
            of = 1
            for x in range(d+1, n):
                boad[x][i] -= 1
                if i + of < n:
                    boad[x][i + of] -= 1
                if i - of >= 0:
                    boad[x][i - of] -= 1
                of += 1

        def nqueens(n, d):
            if d == n:
                solution = [
                    ''.join([if_case(boad[x][y]) for y in range(n)])
                    for x in range(n)
                ]
                self.res.append(solution)
                return

            for i in range(n):
                if boad[d][i] == 0:
                    boad[d][i] = -1
                    mask(n, d, i)

                    nqueens(n, d+1)

                    demask(n, d, i)
                    boad[d][i] = 0

        nqueens(n, 0)
        return self.res
                
