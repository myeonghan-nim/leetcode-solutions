class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # 부호를 뒤집어 최소 힙을 최대 힙처럼 쓰고, 가장 무거운 두 돌을 꺼내 부딪친 뒤 남은 조각을 다시 넣는다
        # 시간 복잡도: O(n log n)
        heap = [-stone for stone in stones]
        heapify(heap)
        while len(heap) > 1:
            heaviest = -heappop(heap)
            second = -heappop(heap)
            if heaviest != second:
                heappush(heap, second - heaviest)
        return -heap[0] if heap else 0
