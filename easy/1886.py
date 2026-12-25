class Solution:
    def findRotation(self, mat: List[List[int]], target: List[List[int]]) -> bool:
        # 시계 방향 90도 회전은 행의 순서를 뒤집은 뒤 행과 열을 바꾸는 것과 같다. 네 가지 방향을 차례로 만들어 target과 같은지 확인한다
        # 시간 복잡도: O(n²)
        for _ in range(4):
            if mat == target:
                return True
            mat = [list(row) for row in zip(*mat[::-1])]
        return False
