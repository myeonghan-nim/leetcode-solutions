class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        # 행마다 1이 앞쪽에 몰려 있어 첫 0의 위치가 군인 수이므로 이분 탐색으로 찾고, (군인 수, 행 번호)가 작은 순으로 k개를 고른다
        # 시간 복잡도: O(m log n + m log k)
        def soldiers(row):
            # 내림차순인 행을 부호를 뒤집어 오름차순으로 보고 0이 처음 나오는 위치를 찾는다
            return bisect_left(mat[row], 0, key=lambda value: -value)

        return nsmallest(k, range(len(mat)), key=lambda row: (soldiers(row), row))
