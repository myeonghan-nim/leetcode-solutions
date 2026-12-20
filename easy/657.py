class Solution:
    def judgeCircle(self, moves: str) -> bool:
        # 위와 아래로 움직인 횟수가 같고 왼쪽과 오른쪽으로 움직인 횟수가 같아야 원점으로 돌아온다
        # 시간 복잡도: O(n)
        return moves.count('U') == moves.count('D') and moves.count('L') == moves.count('R')
