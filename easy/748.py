class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        # 번호판의 알파벳 개수를 세고, 그 개수를 모두 담는 단어 가운데 가장 짧은 첫 단어를 고른다. L은 단어 길이의 합이다
        # 시간 복잡도: O(L)
        needed = Counter(char.lower() for char in licensePlate if char.isalpha())
        best = None
        for word in words:
            if (best is None or len(word) < len(best)) and not needed - Counter(word):
                best = word
        return best
