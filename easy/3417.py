class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        # 지그재그로 한 칸씩 건너뛰면 행과 열 번호의 합이 짝수인 칸만 밟는다. 짝수 행은 0번 열부터, 홀수 행은 1번 열부터 두 칸 간격으로 고르고 홀수 행은 뒤집는다
        # 시간 복잡도: O(m·n)
        visited = []
        for i, row in enumerate(grid):
            if i % 2 == 0:
                visited.extend(row[::2])
            else:
                visited.extend(reversed(row[1::2]))
        return visited
