class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        # zip(*matrix)로 열마다 최댓값을 먼저 구해 두고, 새 행렬을 만들면서 -1인 칸만 그 열의 최댓값으로 채운다
        # 시간 복잡도: O(m·n)
        column_max = [max(column) for column in zip(*matrix)]
        return [[column_max[j] if value == -1 else value for j, value in enumerate(row)] for row in matrix]
