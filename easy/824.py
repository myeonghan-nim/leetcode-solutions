class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        # 단어마다 자음으로 시작하면 첫 글자를 뒤로 옮기고, "ma"와 단어 순번만큼의 "a"를 붙인다
        # 시간 복잡도: O(n²)
        words = []
        for index, word in enumerate(sentence.split(), 1):
            if word[0] not in 'aeiouAEIOU':
                word = word[1:] + word[0]
            words.append(word + 'ma' + 'a' * index)
        return ' '.join(words)
