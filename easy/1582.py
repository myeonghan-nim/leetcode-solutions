class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        # 행의 합과 열의 합을 미리 구해 두고, 값이 1이면서 그 행과 열의 합이 모두 1인 칸을 센다
        # 시간 복잡도: O(m * n)
        row_sums = [sum(row) for row in mat]
        col_sums = [sum(col) for col in zip(*mat)]
        return sum(mat[r][c] == 1 and row_sums[r] == 1 and col_sums[c] == 1 for r in range(len(mat)) for c in range(len(mat[0])))
