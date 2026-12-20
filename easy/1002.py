class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        # 단어마다 글자 개수를 세고 Counter의 &로 글자별 최솟값만 남기면, 모든 단어에 공통으로 나오는 글자와 횟수가 된다. L은 단어 길이의 합이다
        # 시간 복잡도: O(L)
        common = Counter(words[0])
        for word in words[1:]:
            common &= Counter(word)
        return list(common.elements())
