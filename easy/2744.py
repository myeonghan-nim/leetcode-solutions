class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        # 앞에서 본 단어를 집합에 담아 두고, 지금 단어를 뒤집은 것이 집합에 있으면 한 쌍으로 센다. 단어가 모두 다르므로 한 단어가 두 쌍에 들어가지 않는다
        # 시간 복잡도: O(n)
        seen = set()
        pairs = 0
        for word in words:
            if word[::-1] in seen:
                pairs += 1
            seen.add(word)
        return pairs
