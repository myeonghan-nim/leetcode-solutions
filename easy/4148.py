class Solution:
    def calculateScore(self, word: str, chars: str, limits: List[int]) -> int:
        # word의 글자별 횟수를 세어 두고, chars의 글자마다 횟수와 한도 중 작은 쪽을 더한다
        # 시간 복잡도: O(n + m)
        counts = Counter(word)
        return sum(min(counts[char], limit) for char, limit in zip(chars, limits))
