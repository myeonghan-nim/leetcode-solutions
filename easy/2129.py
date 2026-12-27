class Solution:
    def capitalizeTitle(self, title: str) -> str:
        # 단어마다 길이가 2 이하면 모두 소문자로, 아니면 첫 글자만 대문자로 바꾼다. capitalize가 나머지 글자를 소문자로 내려 준다
        # 시간 복잡도: O(n)
        return " ".join(word.lower() if len(word) <= 2 else word.capitalize() for word in title.split())
