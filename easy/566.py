class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        # 원소 개수가 같을 때만 행 순서대로 펼친 원소를 c개씩 잘라 r개의 행을 만든다
        # 시간 복잡도: O(m * n)
        if len(mat) * len(mat[0]) != r * c:
            return mat
        flat = [num for row in mat for num in row]
        return [flat[i : i + c] for i in range(0, r * c, c)]
