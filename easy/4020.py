class Solution:
    def elevatorRequests(self, n: int, requests: List[int]) -> int:
        # 0층에서 시작해 요청마다 지금 층과의 차이를 더하며 옮겨 간다. m은 요청의 수다
        # 시간 복잡도: O(m)
        total = 0
        current = 0
        for floor in requests:
            total += abs(floor - current)
            current = floor
        return total
