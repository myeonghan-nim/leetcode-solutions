class Solution:
    def oddString(self, words: List[str]) -> str:
        # 단어마다 이웃한 글자의 차이를 튜플로 만들고 같은 튜플끼리 단어를 모으면, 단어가 하나뿐인 묶음에 답이 있다. k는 단어의 길이다
        # 시간 복잡도: O(n * k)
        words_by_difference = defaultdict(list)
        for word in words:
            difference = tuple(ord(b) - ord(a) for a, b in zip(word, word[1:]))
            words_by_difference[difference].append(word)
        return next(group[0] for group in words_by_difference.values() if len(group) == 1)
