class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        # pref로 시작하는 단어를 센다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        return sum(word.startswith(pref) for word in words)
