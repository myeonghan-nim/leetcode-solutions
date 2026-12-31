class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        # 2 x 2 정사각형 네 곳마다 검은 칸을 센다. 검은 칸이 정확히 2개일 때만 한 칸을 바꿔서는 한 색으로 만들 수 없다
        # 시간 복잡도: O(1)
        for row in range(2):
            for col in range(2):
                blacks = sum(grid[row + i][col + j] == "B" for i in range(2) for j in range(2))
                if blacks != 2:
                    return True
        return False
