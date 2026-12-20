class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        # 위에서 본 넓이는 0이 아닌 칸 수, 앞과 옆에서 본 넓이는 각 열과 각 행의 최댓값 합이다
        # 시간 복잡도: O(n²)
        top = sum(height > 0 for row in grid for height in row)
        front = sum(max(row) for row in grid)
        side = sum(max(column) for column in zip(*grid))
        return top + front + side
