class Solution:
    def sortSentence(self, s: str) -> str:
        # 단어 끝의 숫자가 원래 자리이므로, 숫자를 떼어 낸 단어를 그 자리에 놓고 공백으로 이어 붙인다
        # 시간 복잡도: O(n)
        shuffled = s.split()
        words = [""] * len(shuffled)
        for word in shuffled:
            words[int(word[-1]) - 1] = word[:-1]
        return " ".join(words)
