class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        # 행마다 좌우를 뒤집고 각 값을 1에서 빼 0과 1을 바꾼다
        # 시간 복잡도: O(n²)
        return [[1 - pixel for pixel in reversed(row)] for row in image]
