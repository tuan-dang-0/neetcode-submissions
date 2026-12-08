class MinStack:

    def __init__(self):

        self.minStk = []
        self.currMin = None
        

    def push(self, val: int) -> None:

        if self.currMin == None or val < self.currMin:
            self.currMin = val
        
        self.minStk.append((val, self.currMin))
        

    def pop(self) -> None:
        self.minStk.pop()
        if self.minStk:
            self.currMin = self.minStk[-1][1]
        else:
            self.currMin = None
        

    def top(self) -> int:
        return self.minStk[-1][0]
        

    def getMin(self) -> int:
        return self.currMin
        
