class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        # 3 x 3 구역의 왼쪽 위 칸 (i, j)마다 아홉 칸 중 가장 큰 값을 구한다
        # 시간 복잡도: O(n²)
        n = len(grid)
        return [[max(grid[row][col] for row in range(i, i + 3) for col in range(j, j + 3)) for j in range(n - 2)] for i in range(n - 2)]
