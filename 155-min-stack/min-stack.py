class MinStack:

    def __init__(self):
        self.stack = []
        
    def push(self, value: int) -> None:
        if not self.stack:
            self.stack.append((value, value))
        else:
            min_value  = min(self.stack[-1][1], value)
            self.stack.append((value, min_value))
    
    def pop(self) -> None:
        if self.stack:
            self.stack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        return -1

    def getMin(self) -> int:
        if self.stack:
            return self.stack[-1][1]
        return -1
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()