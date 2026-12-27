class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        # 단어는 공백 하나로 나뉘므로 문장의 단어 수는 공백 수에 1을 더한 값이다. L은 모든 문장 길이의 합이다
        # 시간 복잡도: O(L)
        return max(sentence.count(" ") for sentence in sentences) + 1
