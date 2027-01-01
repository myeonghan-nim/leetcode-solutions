class Solution:
    def findDegrees(self, matrix: List[List[int]]) -> List[int]:
        # 인접 행렬의 한 행에서 1의 수가 곧 그 정점에 연결된 간선의 수이므로 행마다 합을 구한다
        # 시간 복잡도: O(n²)
        return [sum(row) for row in matrix]
