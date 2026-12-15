class MyQueue:
    # 넣는 스택과 꺼내는 스택을 따로 두고, 꺼내는 스택의 맨 위가 항상 가장 먼저 들어온 원소가 되게 한다
    # 시간 복잡도: 모든 연산 분할 상환 O(1)

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        self.peek()
        return self.out_stack.pop()

    def peek(self) -> int:
        # 꺼내는 스택이 비었을 때만 넣는 스택을 통째로 옮겨 순서를 뒤집는다. 원소마다 옮겨지는 횟수가 한 번뿐이다
        # 시간 복잡도: 분할 상환 O(1)
        if not self.out_stack:  # 비어 있지 않을 때 옮기면 먼저 들어온 원소 위에 나중 원소가 쌓여 순서가 깨진다
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack
