class Solution:
    def similarPairs(self, words: List[str]) -> int:
        # 단어를 글자 집합으로 바꿔 같은 집합끼리 센다. 집합이 같은 단어가 c개면 그 안에서 c(c - 1) / 2쌍이 나온다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        counts = Counter(frozenset(word) for word in words)
        return sum(count * (count - 1) // 2 for count in counts.values())
