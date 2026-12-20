class Solution:
    def isBoomerang(self, points: List[List[int]]) -> bool:
        # 세 점이 서로 다르고 한 직선 위에 있지 않으면 두 벡터의 외적이 0이 아니다
        # 시간 복잡도: O(1)
        (x1, y1), (x2, y2), (x3, y3) = points
        return (x2 - x1) * (y3 - y1) != (x3 - x1) * (y2 - y1)
