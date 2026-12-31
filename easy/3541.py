class Solution:
    def maxFreqSum(self, s: str) -> int:
        # 글자마다 횟수를 센 뒤 모음과 자음에서 가장 큰 횟수를 각각 구해 더한다. 한쪽이 아예 없으면 0으로 친다
        # 시간 복잡도: O(n)
        max_vowel = max_consonant = 0
        for char, count in Counter(s).items():
            if char in "aeiou":
                max_vowel = max(max_vowel, count)
            else:
                max_consonant = max(max_consonant, count)
        return max_vowel + max_consonant
