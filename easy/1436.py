class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        # 도착 도시는 어떤 경로의 출발지로도 나오지 않으므로, 출발지 집합에 없는 도착지를 찾는다
        # 시간 복잡도: O(n)
        origins = {origin for origin, _ in paths}
        for _, destination in paths:
            if destination not in origins:
                return destination
