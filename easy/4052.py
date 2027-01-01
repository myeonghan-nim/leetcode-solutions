class Solution:
    def cyclicShift(self, n: int, grid: List[List[int]], rowShift: List[int], colShift: List[int]) -> List[List[int]]:
        # 행은 밀 칸 수에서 잘라 앞뒤를 바꿔 붙인다. 열은 결과의 (i, j)에 올 값이 colShift[j]칸 아래에 있으므로 그 자리에서 가져온다
        # 시간 복잡도: O(n²)
        shifted = [row[shift:] + row[:shift] for row, shift in zip(grid, rowShift)]
        return [[shifted[(i + colShift[j]) % n][j] for j in range(n)] for i in range(n)]
