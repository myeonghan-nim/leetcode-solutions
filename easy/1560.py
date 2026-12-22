class Solution:
    def mostVisited(self, n: int, rounds: list[int]) -> list[int]:
        # 중간에 도는 바퀴는 모든 구역을 똑같이 한 번씩 지나므로, 시작 구역에서 마지막 구역까지의 구간만 한 번 더 들른다
        # 시간 복잡도: O(n)
        start, end = rounds[0], rounds[-1]
        if start <= end:
            return list(range(start, end + 1))
        return list(range(1, end + 1)) + list(range(start, n + 1))
