class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
        # 값은 모두 1부터 n 사이이므로, 행과 열마다 서로 다른 값이 n개면 1부터 n까지가 빠짐없이 들어 있다. zip(*matrix)가 열을 차례로 꺼내 준다
        # 시간 복잡도: O(n²)
        n = len(matrix)
        return all(len(set(row)) == n for row in matrix) and all(len(set(column)) == n for column in zip(*matrix))
