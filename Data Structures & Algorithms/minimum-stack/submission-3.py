import heapq

class MinStack:

    def __init__(self):
        self.stack = []
        # add min stack
        self.min = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # just keep track of current stack min in its state
        nextmin = min(val, self.min[-1] if self.min else val)
        self.min.append(nextmin)

    def pop(self) -> None:
        self.stack.pop()
        self.min.pop()


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]
