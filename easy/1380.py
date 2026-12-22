class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        # 모든 수가 서로 다르므로, 행 최솟값들과 열 최댓값들에 함께 들어 있는 수가 행에서 가장 작고 열에서 가장 큰 수다
        # 시간 복잡도: O(m * n)
        row_mins = {min(row) for row in matrix}
        col_maxes = {max(col) for col in zip(*matrix)}
        return list(row_mins & col_maxes)
