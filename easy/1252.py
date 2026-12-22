class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        # 행과 열마다 증가 횟수가 홀수인지만 기록하면, 칸의 값은 행과 열 중 한쪽만 홀수 번일 때 홀수다. k는 indices의 길이다
        # 시간 복잡도: O(m + n + k)
        row_odd = [False] * m
        col_odd = [False] * n
        for r, c in indices:
            row_odd[r] = not row_odd[r]
            col_odd[c] = not col_odd[c]
        odd_rows, odd_cols = sum(row_odd), sum(col_odd)
        return odd_rows * (n - odd_cols) + odd_cols * (m - odd_rows)
