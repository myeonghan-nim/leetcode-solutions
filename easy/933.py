class RecentCounter:
    # 요청 시각이 늘어나기만 하므로 큐에 쌓아 두고, 3000밀리초보다 오래된 요청을 앞에서 버린다
    # 시간 복잡도: ping 분할 상환 O(1)

    def __init__(self):
        self.requests = deque()

    def ping(self, t: int) -> int:
        self.requests.append(t)
        while self.requests[0] < t - 3000:
            self.requests.popleft()
        return len(self.requests)
