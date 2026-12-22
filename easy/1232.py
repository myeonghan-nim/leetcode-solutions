class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
        # 첫 두 점이 만드는 방향과 첫 점에서 각 점으로 가는 방향이 나란한지 외적으로 확인한다. 나눗셈을 쓰지 않아 수직선도 그대로 처리된다
        # 시간 복잡도: O(n)
        (x0, y0), (x1, y1) = coordinates[:2]
        dx, dy = x1 - x0, y1 - y0
        return all(dx * (y - y0) == dy * (x - x0) for x, y in coordinates)
