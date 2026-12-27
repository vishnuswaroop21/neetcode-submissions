class MinStack:

    def __init__(self):
        self.stk = []
        

    def push(self, val: int) -> None:
        return self.stk.append(val)

    def pop(self) -> None:
         
        self.stk.pop()
        return None
        

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        return  min(self.stk)
        
