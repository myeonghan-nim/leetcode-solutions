class Solution:
    def scoreOfString(self, s: str) -> int:
        # zip(s, s[1:])로 이웃한 두 글자를 짝지어, 아스키 값 차이의 절댓값을 모두 더한다
        # 시간 복잡도: O(n)
        return sum(abs(ord(char1) - ord(char2)) for char1, char2 in zip(s, s[1:]))
