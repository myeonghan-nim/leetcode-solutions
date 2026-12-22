class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        # 한 방향으로 가는 거리를 구하면 반대 방향은 전체에서 그만큼 뺀 값이므로 둘 중 작은 쪽을 고른다
        # 시간 복잡도: O(n)
        start, destination = sorted((start, destination))
        one_way = sum(distance[start:destination])
        return min(one_way, sum(distance) - one_way)
