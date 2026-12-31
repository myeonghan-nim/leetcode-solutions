class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        # 정사각형의 위쪽 행과 아래쪽 행을 짝지어, y열부터 k칸만 서로 바꾸며 가운데로 모인다
        # 시간 복잡도: O(k²)
        for i in range(k // 2):
            top, bottom = grid[x + i], grid[x + k - 1 - i]
            top[y : y + k], bottom[y : y + k] = bottom[y : y + k], top[y : y + k]
        return grid
