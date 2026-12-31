class NeighborSum:
    # 격자의 값은 모두 다르므로 값마다 이웃의 합이 정해져 있다. 처음에 모든 칸의 두 가지 합을 구해 두고, 물어볼 때는 꺼내기만 한다
    # 시간 복잡도: 초기화 O(n²), adjacentSum과 diagonalSum O(1)

    def __init__(self, grid: List[List[int]]):
        n = len(grid)

        def neighbor_sum(row: int, col: int, directions: List[tuple]) -> int:
            return sum(grid[row + dr][col + dc] for dr, dc in directions if 0 <= row + dr < n and 0 <= col + dc < n)

        self.adjacent = {}
        self.diagonal = {}
        for row in range(n):
            for col in range(n):
                value = grid[row][col]
                self.adjacent[value] = neighbor_sum(row, col, [(-1, 0), (1, 0), (0, -1), (0, 1)])
                self.diagonal[value] = neighbor_sum(row, col, [(-1, -1), (-1, 1), (1, -1), (1, 1)])

    def adjacentSum(self, value: int) -> int:
        return self.adjacent[value]

    def diagonalSum(self, value: int) -> int:
        return self.diagonal[value]
