class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        # 글자를 'a'부터의 거리(0에서 9까지)로 바꿔 십진수의 자릿수로 읽으면 단어의 숫자 값이 된다. 앞의 두 값의 합을 셋째 값과 비교한다
        # 시간 복잡도: O(n)
        def numeric_value(word: str) -> int:
            value = 0
            for ch in word:
                value = value * 10 + ord(ch) - ord("a")
            return value

        return numeric_value(firstWord) + numeric_value(secondWord) == numeric_value(targetWord)
