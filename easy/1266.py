class Solution:
    def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
        # 대각선 이동이 가로와 세로를 한 번에 줄여 주므로, 두 점 사이에 걸리는 시간은 가로 차이와 세로 차이 중 큰 값이다
        # 시간 복잡도: O(n)
        return sum(max(abs(x2 - x1), abs(y2 - y1)) for (x1, y1), (x2, y2) in zip(points, points[1:]))
