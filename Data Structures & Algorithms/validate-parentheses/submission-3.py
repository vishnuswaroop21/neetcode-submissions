class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        for c in s:
            if c in '([{':
                stk.append(c)
            elif len(stk) > 0 and ((stk[-1] =='[' and ']'== c) or (stk[-1] =='(' and ')'== c) or (stk[-1] =='{' and '}'== c)):
                stk.pop()
            else:
                return False

        return True if stk == [] else False

        