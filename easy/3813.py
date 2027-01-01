class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        # 모음의 수를 세고, 전체 영문자 수에서 빼 자음의 수를 구한다. 자음이 없으면 0으로 나누게 되므로 따로 처리한다
        # 시간 복잡도: O(n)
        vowels = sum(char in "aeiou" for char in s)
        consonants = sum(char.isalpha() for char in s) - vowels
        return vowels // consonants if consonants else 0
