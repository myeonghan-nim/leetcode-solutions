class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        # 마지막 수를 둔 사람만 이길 수 있으므로, 그 사람의 수만 모아 어느 행이나 열이나 대각선을 3칸 채웠는지 확인한다
        # 시간 복잡도: O(1)
        rows, cols = [0] * 3, [0] * 3
        diagonal = anti_diagonal = 0
        for r, c in moves[::-2]:
            rows[r] += 1
            cols[c] += 1
            if r == c:
                diagonal += 1
            if r + c == 2:
                anti_diagonal += 1
        if 3 in rows + cols + [diagonal, anti_diagonal]:
            return "A" if len(moves) % 2 else "B"
        return "Draw" if len(moves) == 9 else "Pending"
