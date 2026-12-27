class Solution:
    def trap(self, height: List[int]) -> int:
        h2 = [-1]+height+[-1]
        lp = max(height)
        le = len(height)
        heg = 0
        for i in range (lp):
            l = 0
            r = 1
            #print (h2)
            while (r < le and l<r):

                if h2[l] < 1:
                    l+=1
                    while h2[l] < 1 and l < le:
                        l+=1
                    r = l+1
                else:
                    while h2[r] < 1 and r < le:
                        r+=1
                    if  r <=le and h2[r] >0:
                        #print(l,r)
                        heg+=r-l-1
                        l = r
                        r = l+1


            h2 = [ i-1 for i in h2]
        return heg




        