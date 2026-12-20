class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:
        # 모든 연산이 왼쪽 위 구석부터 더하므로, 모든 연산이 겹치는 가장 작은 행 수와 열 수의 직사각형이 최댓값을 가진 칸이다
        # 시간 복잡도: O(k)
        rows = min((a for a, _ in ops), default=m)
        cols = min((b for _, b in ops), default=n)
        return rows * cols
