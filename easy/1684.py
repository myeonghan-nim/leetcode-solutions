class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        # 허용된 글자를 집합에 담아 두고, 모든 글자가 그 집합에 들어 있는 단어를 센다. S는 모든 단어 길이의 합이다
        # 시간 복잡도: O(S)
        allowed_chars = set(allowed)
        return sum(allowed_chars.issuperset(word) for word in words)
