class Solution:

    def generateParenthesis(self, n: int) -> List[str]:


        res = []
        def bt(l,r,cur,res):
            if l == n and r == n:
                res.append(cur)
                return
            if l < n :
                bt (l+1,r,cur+'(',res)
            
            if l > r:
                bt (l,r+1,cur+')',res)
        bt(0,0,'',res)

        return res
