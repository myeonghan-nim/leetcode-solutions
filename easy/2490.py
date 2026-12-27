class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        # 문장의 첫 글자와 끝 글자가 같고, 공백마다 바로 앞 글자와 바로 뒤 글자가 같은지 확인한다
        # 시간 복잡도: O(n)
        if sentence[0] != sentence[-1]:
            return False
        return all(sentence[i - 1] == sentence[i + 1] for i, char in enumerate(sentence) if char == " ")
