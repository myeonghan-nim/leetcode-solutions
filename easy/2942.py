class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        # 글자 x가 들어 있는 단어의 인덱스만 모은다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        return [i for i, word in enumerate(words) if x in word]
