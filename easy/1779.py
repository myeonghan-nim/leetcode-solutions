class Solution:
    def nearestValidPoint(self, x: int, y: int, points: List[List[int]]) -> int:
        # x좌표나 y좌표가 같은 점만 후보로 삼아 맨해튼 거리가 더 작을 때만 답을 바꾼다. 거리가 같으면 바꾸지 않으므로 앞선 인덱스가 남는다
        # 시간 복잡도: O(n)
        nearest = -1
        nearest_distance = inf
        for i, (a, b) in enumerate(points):
            if a == x or b == y:
                distance = abs(a - x) + abs(b - y)
                if distance < nearest_distance:
                    nearest, nearest_distance = i, distance
        return nearest
