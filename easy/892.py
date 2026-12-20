class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
        # 높이 v인 기둥 하나의 겉넓이는 4v + 2이고, 이웃한 두 기둥이 맞닿은 면은 낮은 쪽 높이만큼 양쪽에서 하나씩 가려진다
        # 시간 복잡도: O(n²)
        n = len(grid)
        area = 0
        for r in range(n):
            for c in range(n):
                height = grid[r][c]
                if height:
                    area += 4 * height + 2
                if r + 1 < n:
                    area -= 2 * min(height, grid[r + 1][c])
                if c + 1 < n:
                    area -= 2 * min(height, grid[r][c + 1])
        return area
