class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        # 파이썬의 힙은 최소 힙이므로 부호를 바꿔 넣어 가장 큰 더미를 꺼내고, 제곱근의 정수 부분으로 줄여 다시 넣기를 k번 한다
        # 시간 복잡도: O(n + k log n)
        heap = [-gift for gift in gifts]
        heapify(heap)
        for _ in range(k):
            heappush(heap, -isqrt(-heappop(heap)))
        return -sum(heap)
