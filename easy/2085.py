class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        # 두 배열에서 단어마다 나온 횟수를 각각 세고, 양쪽 모두에서 정확히 한 번 나온 단어를 센다
        # 시간 복잡도: O(n + m)
        counts1 = Counter(words1)
        counts2 = Counter(words2)
        return sum(count == 1 and counts2[word] == 1 for word, count in counts1.items())
