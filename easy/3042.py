class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        # i < j인 모든 쌍에 대해 words[i]가 words[j]의 접두사이면서 접미사인지 확인한다. L은 단어의 길이다
        # 시간 복잡도: O(n²·L)
        count = 0
        for j, word in enumerate(words):
            for i in range(j):
                if word.startswith(words[i]) and word.endswith(words[i]):
                    count += 1
        return count
