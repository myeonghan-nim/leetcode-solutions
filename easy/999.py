class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        # 룩의 위치에서 네 방향으로 나아가다 처음 만나는 말이 폰이면 잡을 수 있고, 비숍이면 막힌다
        # 시간 복잡도: O(1)
        row, col = next((r, c) for r in range(8) for c in range(8) if board[r][c] == 'R')
        captures = 0
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8 and board[r][c] == '.':
                r, c = r + dr, c + dc
            if 0 <= r < 8 and 0 <= c < 8 and board[r][c] == 'p':
                captures += 1
        return captures
