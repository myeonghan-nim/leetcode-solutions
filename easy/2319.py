class Solution:
    def checkXMatrix(self, grid: List[List[int]]) -> bool:
        # 칸마다 대각선 위에 있는지(i == j 또는 i + j == n - 1)와 값이 0이 아닌지가 서로 일치하는지 확인한다
        # 시간 복잡도: O(n²)
        n = len(grid)
        return all((i == j or i + j == n - 1) == (grid[i][j] != 0) for i in range(n) for j in range(n))
