class Solution:
    def removeAnagrams(self, words: List[str]) -> List[str]:
        # 글자를 정렬한 결과가 바로 앞 단어와 다른 단어만 남긴다. 지워지는 단어는 남은 앞 단어와 애너그램이므로, 원래 배열의 바로 앞 단어와 비교해도 결과가 같다. k는 단어의 최대 길이다
        # 시간 복잡도: O(n * k log k)
        return [words[0]] + [word for prev, word in zip(words, words[1:]) if sorted(prev) != sorted(word)]
