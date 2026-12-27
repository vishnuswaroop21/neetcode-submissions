class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.res = []
        self.part = []
        self.l = len(s)
        def dfs(i):
            if i >= self.l:
                self.res.append(self.part.copy())
                return 
            for j in range(i,self.l):
                if self.isPali(s,i,j):
                    self.part.append(s[i : j+1])
                    dfs(j+1)
                    self.part.pop()
        dfs(0)
        return self.res
    def isPali(self,s,l,r):
        par = s[l:r+1]
        if par == par[::-1]:
            return True 
        return False 

                    
