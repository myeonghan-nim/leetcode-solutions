class MyStack:
    # 큐 하나만 쓰고, push할 때마다 앞에 있던 원소를 모두 뒤로 돌려 새 원소가 큐의 맨 앞에 오게 한다
    # 시간 복잡도: push O(n), 나머지 O(1)

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        self.queue.append(x)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self) -> int:
        return self.queue.popleft()

    def top(self) -> int:
        return self.queue[0]

    def empty(self) -> bool:
        return not self.queue
