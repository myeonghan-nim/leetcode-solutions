class Solution:
    def deleteGreatestValue(self, grid: List[List[int]]) -> int:
        # 행마다 정렬하면 같은 연산에서 지워지는 값들이 같은 열에 모이므로, 열마다 가장 큰 값을 더한다
        # 시간 복잡도: O(m * n log n)
        for row in grid:
            row.sort()
        return sum(max(column) for column in zip(*grid))
