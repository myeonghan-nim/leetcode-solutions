class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        # 모든 대각선이 같은 값이려면 각 칸이 왼쪽 위 칸과 같으면 된다
        # 시간 복잡도: O(m * n)
        return all(matrix[r][c] == matrix[r - 1][c - 1] for r in range(1, len(matrix)) for c in range(1, len(matrix[0])))
