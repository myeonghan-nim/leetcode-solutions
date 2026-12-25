class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        # 두 배열을 각각 하나의 문자열로 이어 붙여 비교한다. S는 모든 문자열 길이의 합이다
        # 시간 복잡도: O(S)
        return "".join(word1) == "".join(word2)
