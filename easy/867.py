class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        # zip(*matrix)가 각 열을 묶어 주므로 열을 그대로 새 행으로 쓴다
        # 시간 복잡도: O(m * n)
        return [list(column) for column in zip(*matrix)]
