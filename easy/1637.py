class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        # 세로 영역의 폭은 x좌표만으로 정해지므로, x좌표를 정렬해 이웃한 값의 차이 중 가장 큰 것을 고른다
        # 시간 복잡도: O(n log n)
        xs = sorted(x for x, _ in points)
        return max(b - a for a, b in zip(xs, xs[1:]))
