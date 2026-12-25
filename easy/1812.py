class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        # 열 글자의 코드와 행 번호를 더한 값의 홀짝이 칸의 색을 정한다. 검은 칸인 a1이 97 + 1로 짝수이므로 홀수면 흰 칸이다
        # 시간 복잡도: O(1)
        return (ord(coordinates[0]) + int(coordinates[1])) % 2 == 1
