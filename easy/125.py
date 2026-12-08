class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 영숫자만 소문자로 남긴 문자열을 만들고, 뒤집은 것과 같은지 비교한다
        # 시간 복잡도: O(n)
        cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
        return cleaned == cleaned[::-1]
