class MyQueue:

    def __init__(self):
        self.front_end = []
        self.back_end = []
        self.valid_length = 0

    def push(self, x: int) -> None:
        self.front_end.append(x)
        
    def pop(self) -> int:
        while(self.front_end):
            self.back_end.append(self.front_end.pop())

        popped = self.back_end.pop()

        while(self.back_end):
            self.front_end.append(self.back_end.pop())

        return popped

    def peek(self) -> int:
        while(self.front_end):
            self.back_end.append(self.front_end.pop())

        peeked = self.back_end.pop()
        self.back_end.append(peeked)

        while(self.back_end):
            self.front_end.append(self.back_end.pop())

        return peeked

    def empty(self) -> bool:
        if(not self.front_end):
            return True

        else:
            return False
