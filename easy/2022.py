class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        # 원소 수가 m * n과 같을 때만 만들 수 있다. 앞에서부터 n개씩 잘라 행으로 삼는다
        # 시간 복잡도: O(m * n)
        if len(original) != m * n:
            return []
        return [original[i : i + n] for i in range(0, m * n, n)]
