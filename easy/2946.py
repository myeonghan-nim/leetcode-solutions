class Solution:
    def areSimilar(self, mat: List[List[int]], k: int) -> bool:
        # 왼쪽으로 k칸 밀어 원래와 같다면 오른쪽으로 밀어도 같으므로, 모든 행을 왼쪽으로 민 결과만 비교한다. 열의 수만큼 밀면 제자리이므로 k를 열의 수로 나눈 나머지만 민다
        # 시간 복잡도: O(m·n)
        shift = k % len(mat[0])
        return all(row == row[shift:] + row[:shift] for row in mat)
