class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        # 행과 열이 모두 내림차순이므로 오른쪽 위에서 출발해, 음수면 그 열의 아래쪽이 전부 음수이니 한꺼번에 세고 왼쪽으로, 아니면 아래로 내려간다
        # 시간 복잡도: O(m + n)
        m, n = len(grid), len(grid[0])
        count = 0
        row, col = 0, n - 1
        while row < m and col >= 0:
            if grid[row][col] < 0:
                count += m - row
                col -= 1
            else:
                row += 1
        return count
