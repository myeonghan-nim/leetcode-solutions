class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        # 세 경우는 각각 모두 대문자(isupper), 모두 소문자(islower), 첫 글자만 대문자(istitle)와 같다
        # 시간 복잡도: O(n)
        return word.isupper() or word.islower() or word.istitle()
