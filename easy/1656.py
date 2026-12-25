class OrderedStream:
    # id 순서대로 값을 담을 자리를 미리 만들어 두고, 다음에 내보낼 자리를 가리키는 포인터를 값이 채워진 곳 끝까지 밀며 그 구간을 내보낸다
    # 시간 복잡도: insert 분할 상환 O(1)

    def __init__(self, n: int):
        # 끝에 빈 칸을 하나 더 두어 포인터가 범위를 벗어나기 전에 멈추게 한다
        self.values = [None] * (n + 1)
        self.ptr = 0

    def insert(self, idKey: int, value: str) -> List[str]:
        self.values[idKey - 1] = value
        start = self.ptr
        while self.values[self.ptr] is not None:
            self.ptr += 1
        return self.values[start : self.ptr]
