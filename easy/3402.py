class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        # 열마다 위에서 아래로 내려가며, 바로 위의 값보다 크지 않으면 딱 1만큼 크도록 올린다. 필요한 만큼만 올려야 아래 칸의 부담도 가장 작다
        # 시간 복잡도: O(m·n)
        operations = 0
        for column in zip(*grid):
            previous = -1
            for value in column:
                raised = max(value, previous + 1)
                operations += raised - value
                previous = raised
        return operations
