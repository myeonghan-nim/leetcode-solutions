class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        # 옆 칸으로 가면 색이 바뀌므로 열과 행 번호의 합이 짝수인지 홀수인지가 색을 정한다. 두 칸의 번호를 모두 더해 짝수면 같은 색이다
        # 시간 복잡도: O(1)
        return sum(map(ord, coordinate1 + coordinate2)) % 2 == 0
