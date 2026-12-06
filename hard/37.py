class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        # 행, 열, 상자마다 이미 쓴 숫자를 집합으로 들고 백트래킹한다. 매번 넣을 수 있는 숫자가 가장 적은 빈칸부터 채우면 잘못된 가지가 일찍 막혀서, 칸 순서대로 채울 때보다 탐색이 크게 줄어든다
        # 시간 복잡도: 최악 O(9^m), m = 빈칸 수. 실제로는 후보가 적은 칸부터 고르는 덕분에 훨씬 적게 탐색한다
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty_cells = set()
        for row in range(9):
            for column in range(9):
                digit = board[row][column]
                if digit == '.':
                    empty_cells.add((row, column))
                else:
                    rows[row].add(digit)
                    columns[column].add(digit)
                    boxes[row // 3 * 3 + column // 3].add(digit)

        all_digits = set('123456789')

        def candidates(cell: tuple[int, int]) -> set[str]:
            row, column = cell
            return all_digits - rows[row] - columns[column] - boxes[row // 3 * 3 + column // 3]

        def fill() -> bool:
            if not empty_cells:
                return True

            cell = min(empty_cells, key=lambda cell: len(candidates(cell)))
            row, column = cell
            used_sets = (rows[row], columns[column], boxes[row // 3 * 3 + column // 3])
            empty_cells.remove(cell)
            for digit in candidates(cell):
                for used in used_sets:
                    used.add(digit)
                if fill():
                    board[row][column] = digit
                    return True
                for used in used_sets:
                    used.remove(digit)
            empty_cells.add(cell)
            return False

        fill()
