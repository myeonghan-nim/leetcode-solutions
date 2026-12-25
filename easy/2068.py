class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        # word1의 글자 수에서 word2의 글자 수를 빼 글자별 차이를 구하고, 모든 차이의 절댓값이 3 이하인지 확인한다
        # 시간 복잡도: O(n)
        diffs = Counter(word1)
        diffs.subtract(word2)
        return all(abs(diff) <= 3 for diff in diffs.values())
