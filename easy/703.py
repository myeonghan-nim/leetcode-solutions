class KthLargest:
    # 가장 큰 k개만 최소 힙에 남겨 두면 힙의 맨 위가 k번째로 큰 수다
    # 시간 복잡도: 생성 O(n log k), add O(log k)

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heappush(self.heap, val)
        if len(self.heap) > self.k:
            heappop(self.heap)
        return self.heap[0]
