class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        # 직사각형에서 잘라 낼 수 있는 가장 큰 정사각형의 변은 짧은 변의 길이다. 그 값들 중 최댓값이 몇 번 나오는지 센다
        # 시간 복잡도: O(n)
        sides = [min(rectangle) for rectangle in rectangles]
        return sides.count(max(sides))
