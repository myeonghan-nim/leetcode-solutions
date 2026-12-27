class Solution:
    def greatestLetter(self, s: str) -> str:
        # 글자를 집합에 담아 두고, 소문자도 함께 들어 있는 대문자 중 가장 큰 것을 고른다. 없으면 max의 기본값인 빈 문자열을 돌려준다
        # 시간 복잡도: O(n)
        chars = set(s)
        return max((char for char in chars if char.isupper() and char.lower() in chars), default="")
