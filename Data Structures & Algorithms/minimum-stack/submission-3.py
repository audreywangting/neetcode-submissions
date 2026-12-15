class MinStack:
    # use list to implement stack
    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack:
            if val <= self.minstack[-1]:
                self.minstack.append(val)
        else:
            self.minstack.append(val)
        # maintain another stack when pushing

        

    def pop(self) -> None:
        popped = self.stack.pop()
        if popped == self.minstack[-1]:
            self.minstack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        # use minheap to get the min? >> heapify: O(n)
        # maintain another stack!!
        return self.minstack[-1]