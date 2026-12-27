class Solution:
    def cellsInRange(self, s: str) -> List[str]:
        # 열 문자를 바깥 반복으로, 행 숫자를 안쪽 반복으로 돌면 열 먼저, 그다음 행 순서로 정렬된 채 모인다. k는 범위 안에 있는 칸의 수다
        # 시간 복잡도: O(k)
        return [chr(column) + chr(row) for column in range(ord(s[0]), ord(s[3]) + 1) for row in range(ord(s[1]), ord(s[4]) + 1)]
