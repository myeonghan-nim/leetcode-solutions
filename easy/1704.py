class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        # 문자열을 반으로 나눠 앞쪽과 뒤쪽의 모음 수를 각각 세어 비교한다
        # 시간 복잡도: O(n)
        vowels = set("aeiouAEIOU")
        half = len(s) // 2
        return sum(ch in vowels for ch in s[:half]) == sum(ch in vowels for ch in s[half:])
