class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stk = []
        area = 0
        def set_vals(i,height):
            return {'pos':i,'height':height}
        def get_area(i,val):
            return val['height']*(i-val['pos'])
        for i,height in enumerate (heights):
            if len(stk) == 0 or  stk[-1]['height']<= height:
                stk.append(set_vals(i,height))
            elif i != stk[-1]:
                j = i
                while len(stk) >0 and stk[-1]['height']> height:
                    area = max([area,stk[-1]['height'],get_area(i,stk[-1])])
                    j = stk[-1]['pos']
                    stk.pop()
                stk.append(set_vals(j,height))
        lenght_of_list = len(heights)
        while(len(stk)>0):
            comp = stk.pop()
            area = max (area,get_area(lenght_of_list,comp))
        return area 
        