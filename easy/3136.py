class Solution:
    def isValid(self, word: str) -> bool:
        # 길이와 허용된 글자인지를 먼저 확인하고, 알파벳을 모음과 자음으로 나눠 둘 다 나왔는지 본다. 숫자는 어느 쪽에도 넣지 않는다
        # 시간 복잡도: O(n)
        if len(word) < 3 or not word.isalnum():
            return False
        has_vowel = has_consonant = False
        for char in word:
            if char in "aeiouAEIOU":
                has_vowel = True
            elif char.isalpha():
                has_consonant = True
        return has_vowel and has_consonant
