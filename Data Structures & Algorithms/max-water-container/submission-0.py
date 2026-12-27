class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0,len(heights)-1
        max_val = 0
        while (l<r):
            area = (r - l) * min(heights[l], heights[r])
            max_val = max(max_val,area)
            if heights[l]> heights[r]:
                r-=1
            elif heights[l] == heights[r]:
                if l+1 > r-1 and heights[l+1]> heights[r-1]:
                    r -=1
                else:
                    l+=1
            else:
                l+=1
        return max_val

        