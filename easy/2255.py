class Solution:
    def countPrefixes(self, words: List[str], s: str) -> int:
        # s가 그 단어로 시작하는 단어를 센다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        return sum(s.startswith(word) for word in words)
