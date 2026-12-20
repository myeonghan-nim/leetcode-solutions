class Solution:
    def largestTriangleArea(self, points: List[List[int]]) -> float:
        # 점이 50개 이하이므로 세 점의 모든 조합을 보고, 넓이는 신발끈 공식(외적의 절댓값의 절반)으로 구한다
        # 시간 복잡도: O(n³)
        best = 0
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                for k in range(j + 1, n):
                    x3, y3 = points[k]
                    best = max(best, abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)))
        return best / 2
