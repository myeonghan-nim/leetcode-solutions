class Solution:
    def minQueenMoves(self, source: List[int], target: List[int]) -> int:
        # 같은 칸이면 0번, 같은 행이나 열이나 대각선이면 1번이다. 그 밖에는 행을 맞춘 뒤 열을 맞추면 되므로 언제나 2번이다
        # 시간 복잡도: O(1)
        row_diff = abs(source[0] - target[0])
        col_diff = abs(source[1] - target[1])
        if row_diff == col_diff == 0:
            return 0
        if row_diff == 0 or col_diff == 0 or row_diff == col_diff:
            return 1
        return 2
