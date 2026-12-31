class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        # 두 사람의 속도가 같으므로 z까지의 거리가 짧은 사람이 먼저 도착한다
        # 시간 복잡도: O(1)
        distance1, distance2 = abs(x - z), abs(y - z)
        if distance1 == distance2:
            return 0
        return 1 if distance1 < distance2 else 2
