class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        # 이전 행의 이웃한 두 수를 더해 안쪽 원소를 만들고, 양 끝에 1을 붙여 다음 행을 만든다
        # 시간 복잡도: O(numRows^2)
        triangle = [[1]]
        for _ in range(numRows - 1):
            prev = triangle[-1]
            triangle.append([1] + [a + b for a, b in zip(prev, prev[1:])] + [1])
        return triangle
