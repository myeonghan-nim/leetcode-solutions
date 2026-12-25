class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        # 소문자만 들어 있으므로 서로 다른 글자가 26개면 모든 알파벳이 나온 것이다
        # 시간 복잡도: O(n)
        return len(set(sentence)) == 26
