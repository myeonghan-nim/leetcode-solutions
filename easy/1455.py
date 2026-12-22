class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        # 문장을 단어로 나눠 searchWord로 시작하는 첫 단어의 번호를 1부터 세어 돌려준다
        # 시간 복잡도: O(n)
        for position, word in enumerate(sentence.split(), 1):
            if word.startswith(searchWord):
                return position
        return -1
