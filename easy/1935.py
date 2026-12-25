class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        # 고장 난 글자를 집합에 담아 두고, 그 글자가 하나도 들어 있지 않은 단어를 센다
        # 시간 복잡도: O(n)
        broken = set(brokenLetters)
        return sum(broken.isdisjoint(word) for word in text.split())
