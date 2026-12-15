class MyStack:
    # 큐 하나만 쓰고, 큐의 맨 앞이 항상 스택의 맨 위가 되도록 유지한다
    # 시간 복잡도: push O(n), 나머지 O(1)

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        # 새 원소를 뒤에 넣은 뒤 앞에 있던 원소를 모두 뒤로 돌려, 새 원소가 큐의 맨 앞에 오게 한다
        # 시간 복잡도: O(n)
        self.queue.append(x)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self) -> int:
        return self.queue.popleft()

    def top(self) -> int:
        return self.queue[0]

    def empty(self) -> bool:
        return not self.queue
