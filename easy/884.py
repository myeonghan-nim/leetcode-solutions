class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        # 한 문장에만 한 번 나오는 단어는 두 문장을 합쳐 셌을 때 정확히 한 번 나온 단어와 같다
        # 시간 복잡도: O(n + m)
        counts = Counter(s1.split() + s2.split())
        return [word for word, count in counts.items() if count == 1]
