class Solution:
    def nearestDrone(self, drones: List[List[int]], target: List[int]) -> int:
        # 드론마다 목표까지의 거리를 구해, 닿을 수 있으면서 지금까지의 최솟값보다 가까울 때만 답을 바꾼다. 거리가 같으면 바꾸지 않아 작은 인덱스가 남는다
        # 시간 복잡도: O(n)
        tx, ty = target
        nearest = -1
        min_distance = inf
        for i, (x, y, reach) in enumerate(drones):
            distance = abs(x - tx) + abs(y - ty)
            if distance <= reach and distance < min_distance:
                min_distance = distance
                nearest = i
        return nearest
