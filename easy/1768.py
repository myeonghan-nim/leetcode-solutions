class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # 두 문자열에 모두 글자가 있는 구간은 한 글자씩 번갈아 붙이고, 더 긴 쪽에 남은 글자를 뒤에 붙인다
        # 시간 복잡도: O(n + m)
        shorter = min(len(word1), len(word2))
        return "".join(a + b for a, b in zip(word1, word2)) + word1[shorter:] + word2[shorter:]
