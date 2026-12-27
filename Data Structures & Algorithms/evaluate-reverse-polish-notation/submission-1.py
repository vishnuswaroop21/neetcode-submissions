class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stk = []
        for i in tokens:
            if i in '+-*/':
                b  = stk.pop()
                a  = stk.pop()
                match i:
                    case '+': c = a+b
                    case '-': c = a-b
                    case '*': c = a*b 
                    case '/': c = int(a/b)
                stk.append(c)

            else:
                stk.append(int(i))
        return stk.pop()
        