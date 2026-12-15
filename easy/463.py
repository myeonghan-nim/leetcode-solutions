class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # 땅 칸마다 변 4개를 더하고, 위나 왼쪽 칸도 땅이면 맞닿은 변이 두 칸 모두에서 빠지므로 2를 뺀다
        # 시간 복잡도: O(m·n)
        perimeter = 0
        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if not cell:
                    continue
                perimeter += 4
                if r and grid[r - 1][c]:
                    perimeter -= 2
                if c and row[c - 1]:
                    perimeter -= 2
        return perimeter
