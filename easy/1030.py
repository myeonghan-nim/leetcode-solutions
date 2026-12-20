class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> List[List[int]]:
        # 모든 칸을 만든 뒤 중심 칸과의 맨해튼 거리를 기준으로 정렬한다
        # 시간 복잡도: O(R·C log(R·C))
        cells = [[r, c] for r in range(rows) for c in range(cols)]
        return sorted(cells, key=lambda cell: abs(cell[0] - rCenter) + abs(cell[1] - cCenter))
