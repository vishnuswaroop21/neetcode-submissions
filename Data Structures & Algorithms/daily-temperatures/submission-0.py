class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ops = [0]*len(temperatures)
        stack = []
        for i,temp in enumerate (temperatures):
            if len(stack) > 0 and stack[-1][1] < temp:
                while len(stack) > 0 and stack[-1][1] < temp:
                    j,k = stack.pop()
                    ops[j] = i-j
            stack.append((i,temp))
        return ops

            

        