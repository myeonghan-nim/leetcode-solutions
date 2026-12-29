class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        # 행의 합이 곧 1의 개수다. 더 클 때만 답을 바꾸므로 개수가 같으면 앞선 행이 남는다
        # 시간 복잡도: O(m·n)
        result = [0, 0]
        for i, row in enumerate(mat):
            ones = sum(row)
            if ones > result[1]:
                result = [i, ones]
        return result
