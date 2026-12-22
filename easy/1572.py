class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        # 행마다 두 대각선의 칸을 더하고, 한 변이 홀수면 두 번 더해진 가운데 칸을 한 번 뺀다
        # 시간 복잡도: O(n)
        n = len(mat)
        total = sum(mat[i][i] + mat[i][n - 1 - i] for i in range(n))
        if n % 2:
            total -= mat[n // 2][n // 2]
        return total
