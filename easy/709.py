class Solution:
    def toLowerCase(self, s: str) -> str:
        # 문자열의 lower()가 대문자만 소문자로 바꾸고 나머지 글자는 그대로 둔다
        # 시간 복잡도: O(n)
        return s.lower()
