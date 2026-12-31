class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        # 칸 번호가 i * n + j이므로 위아래로 움직이면 n만큼, 좌우로 움직이면 1만큼 번호가 바뀐다. c는 명령의 개수다
        # 시간 복잡도: O(c)
        moves = {"UP": -n, "DOWN": n, "LEFT": -1, "RIGHT": 1}
        return sum(moves[command] for command in commands)
