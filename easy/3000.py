class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        # (대각선 길이의 제곱, 넓이) 튜플로 비교하면 대각선이 긴 쪽이, 같으면 넓이가 큰 쪽이 남는다. 제곱끼리 비교하므로 제곱근이 필요 없다
        # 시간 복잡도: O(n)
        best = (0, 0)
        for length, width in dimensions:
            best = max(best, (length * length + width * width, length * width))
        return best[1]
