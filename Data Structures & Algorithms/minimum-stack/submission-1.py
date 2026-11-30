class MinStack:

    def __init__(self):
        self.stack = []
        self.currmin = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 1:
            self.currmin.append(val)
        else:
            self.currmin.append(min(val, self.currmin[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.currmin.pop()

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.currmin[-1]