class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 칸을 한 번씩만 훑으면서 숫자마다 (행, 숫자), (열, 숫자), (상자, 숫자) 표식을 집합에 넣는다. 이미 들어 있는 표식이 다시 나오면 같은 행, 열, 상자 안에서 숫자가 겹친 것이다. 판이 81칸으로 고정되어 있어 복잡도는 상수다
        # 시간 복잡도: O(1)
        seen = set()
        for row in range(9):
            for column in range(9):
                digit = board[row][column]
                if digit == '.':
                    continue

                marks = (('row', row, digit), ('column', column, digit), ('box', row // 3, column // 3, digit))
                if any(mark in seen for mark in marks):
                    return False
                seen.update(marks)
        return True
