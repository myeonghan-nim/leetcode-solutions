class Solution:
    def numberOfMatches(self, n: int) -> int:
        # 경기마다 정확히 한 팀이 탈락하고 우승팀 하나만 남아야 하므로, 경기 수는 n - 1이다
        # 시간 복잡도: O(1)
        return n - 1
