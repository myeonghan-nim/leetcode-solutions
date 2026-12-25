class Solution:
    def minimumMoves(self, s: str) -> int:
        # 왼쪽부터 보다가 'X'를 만나면 그 자리에서 시작하는 세 칸을 한 번에 바꾸는 것이 가장 이득이므로, 횟수를 늘리고 세 칸을 건너뛴다
        # 시간 복잡도: O(n)
        moves = 0
        i = 0
        while i < len(s):
            if s[i] == "X":
                moves += 1
                i += 3
            else:
                i += 1
        return moves
